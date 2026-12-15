#!/usr/bin/env python3
"""Refresh Eloquent's packaged editorial dependency in local derivative skills."""
import argparse
from contextlib import ExitStack
from dataclasses import dataclass
import fcntl
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / ".eloquent-local" / "consumers.json"
LINK = "references/eloquent/core.md"
FILES = ("core.md", "patterns.md")
VOICE_SECTION = "Voice in creative and experiential prose"
VOICE_FILE = "voice-texture.md"
RECEIPT = "lock.json"
# Derivatives inherit prose workflows and keep their specialist decisions
# in their own entry and references.
SHARED = (
    "Precedence", "Preserve during stylistic edits", "Unsupported specifics",
    "The deletion test", "Audience flow", "Editing workflow", "Drafting workflow",
    "When removing slop empties the draft", "Stop conditions", "Review patterns", "Boundaries",
)


def digest(data):
    return sha256(data).hexdigest()


def json_bytes(value):
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode()


def shared_files(root, with_scanner=False):
    entry = (root / "SKILL.md").read_bytes()
    header = entry.decode().removeprefix("---\n").partition("\n---\n")[0]
    pin = re.search(r'^  derivative-source: "([^"]+)"$', header, re.M)
    source = entry
    if pin:
        if not re.fullmatch(r"revisions/\d{4}-\d{2}-\d{2}/SKILL\.before\.md", pin[1]):
            raise ValueError("Expected a repository-relative frozen derivative source")
        source = (root / pin[1]).read_bytes()
    reference = (root / "references/anti-patterns.md").read_bytes()
    text = source.decode()
    head, separator, body = text.removeprefix("---\n").partition("\n---\n")
    revision = re.search(r'^  revision: "([^"]+)"$', head, re.M)
    if not separator or not revision:
        raise ValueError("Expected Eloquent frontmatter with a revision")
    if not re.search(r"^name: eloquent$", head, re.M):
        raise ValueError("Expected the canonical Eloquent entry")
    parts = re.split(r"^## (.+)\n", body, flags=re.M)
    headings = parts[1::2]
    sections = dict(zip(headings, parts[2::2]))
    missing = [name for name in SHARED if headings.count(name) != 1]
    if missing:
        raise ValueError("Review renamed or duplicate shared sections: " + ", ".join(missing))
    voice_path = f"references/{VOICE_FILE}"
    if VOICE_SECTION in sections:
        voice_link = f"]({voice_path})"
        if headings.count(VOICE_SECTION) != 1 or voice_link not in sections[VOICE_SECTION]:
            raise ValueError(f"Expected one {VOICE_SECTION} section linking to {voice_path}")
    core = ["# Eloquent editorial guidance"]
    for name in headings:
        if name in SHARED or name == VOICE_SECTION:
            core.extend([f"## {name}", sections[name].strip()])
    content = "\n\n".join(core).replace("(references/anti-patterns.md)", "(patterns.md)") + "\n"
    content = content.replace(f"({voice_path})", f"({VOICE_FILE})")
    patterns = reference.decode().replace("SKILL.md", "[the shared editorial guidance](core.md)")
    output = {"core.md": content.encode(), "patterns.md": patterns.encode()}
    # SKILL.md is the logical source key; keep projection receipts stable.
    inputs = {"SKILL.md": digest(source), "references/anti-patterns.md": digest(reference)}
    if VOICE_SECTION in sections:
        texture = (root / voice_path).read_bytes()
        inputs[voice_path] = digest(texture)
        output[VOICE_FILE] = texture
    for name, data in output.items():
        for link in re.findall(r"\[[^\]]*\]\(([^)]+)\)", data.decode()):
            if link.split("#", 1)[0] not in ("", *output):
                raise ValueError(f"Review dependency reference in {name}: {link}")
    if with_scanner:
        scanner = (root / "scripts/slop_scan.py").read_bytes()
        inputs["scripts/slop_scan.py"] = digest(scanner)
        output["slop_scan.py"] = scanner
    output[RECEIPT] = json_bytes({
        "schema": 1, "provider": "eloquent", "revision": revision[1],
        "inputs": inputs,
        "files": {name: digest(data) for name, data in output.items()},
    })
    return output


@dataclass
class Consumer:
    root: Path
    changed: bool
    retired: tuple = ()


def consumer_name(root):
    entry = (root / "SKILL.md").read_text()
    name = re.search(r"^name: ([\w-]+)$", entry.split("\n---\n", 1)[0], re.M)
    if not name or name[1] == "eloquent" or f"]({LINK})" not in entry:
        raise ValueError(f"{root} must declare its derivative name and link to {LINK}")
    return name[1]


def inspect_consumer(root, output):
    consumer_name(root)
    target = root / "references/eloquent"
    if (root / "references").is_symlink() or target.is_symlink():
        raise ValueError(f"Expected a local resource directory at {target}")
    if not target.exists():
        return Consumer(root, True)
    files = list(target.iterdir())
    if any(p.is_symlink() for p in files):
        raise ValueError(f"Unexpected symlink in {target}")
    lock = target / RECEIPT
    prior = {}
    if lock.exists():
        record = json.loads(lock.read_text())
        if not isinstance(record, dict) or record.get("provider") != "eloquent" or record.get("schema") != 1:
            raise ValueError(f"Unrecognized dependency receipt: {lock}")
        allowed = {*FILES, VOICE_FILE, "slop_scan.py"}
        prior = record.get("files")
        if (not isinstance(prior, dict) or not set(FILES) <= set(prior) <= allowed
                or not all(isinstance(v, str) and re.fullmatch(r"[a-f0-9]{64}", v) for v in prior.values())):
            raise ValueError(f"Unrecognized dependency receipt: {lock}")
    extra = {p.name for p in files} - output.keys()
    unmanaged = extra - prior.keys()
    if unmanaged:
        raise ValueError(f"Unmanaged files in {target}: {sorted(unmanaged)}")
    for filename in extra:
        if digest((target / filename).read_bytes()) != prior[filename]:
            raise ValueError(f"Local edits in {target / filename}; preserve them before updating")
    changed = bool(extra)
    for name, desired in output.items():
        path = target / name
        if not path.exists():
            changed = True
            continue
        actual = path.read_bytes()
        if actual == desired:
            continue
        if name != RECEIPT and digest(actual) != prior.get(name):
            raise ValueError(f"Local edits in {path}; preserve them before updating")
        changed = True
    return Consumer(root, changed, tuple(sorted(extra)))


def update(root, output):
    # Publish the receipt last. A retry accepts files matching either the old
    # receipt or the proposed bundle, including after an interrupted first sync.
    target = root / "references/eloquent"
    state = inspect_consumer(root, output)
    target.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as temp:
        stage = Path(temp)
        for name, data in output.items():
            (stage / name).write_bytes(data)
        for name in output:  # the receipt is the final entry
            if name == RECEIPT:
                for retired in state.retired:
                    (target / retired).unlink()
            path = target / name
            if not path.exists() or path.read_bytes() != output[name]:
                os.replace(stage / name, path)


def registered(path):
    values = json.loads(path.read_text())
    if not isinstance(values, list) or not values or not all(isinstance(v, str) and Path(v).expanduser().is_absolute() for v in values):
        raise ValueError(f"Expected a nonempty JSON array of absolute skill directories in {path}")
    return [Path(value).expanduser() for value in values]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--apply", action="store_true", help="refresh generated resources")
    modes.add_argument("--check", action="store_true", help="check without writing (default)")
    parser.add_argument("--registry", type=Path, default=REGISTRY)
    parser.add_argument("skills", nargs="*", type=Path, help="explicit skill roots, overriding the registry")
    args = parser.parse_args()
    try:
        paths = args.skills or registered(args.registry)
        # Lock the destination directories in a stable order so two checkouts
        # updating an overlapping set of consumers cannot interleave writes.
        roots = sorted({p.resolve(strict=True) for p in paths})
        with ExitStack() as locks:
            for root in roots:
                fd = os.open(root, os.O_RDONLY)
                locks.callback(os.close, fd)
                fcntl.flock(fd, fcntl.LOCK_EX if args.apply else fcntl.LOCK_SH)
            packages = {
                root: shared_files(
                    ROOT,
                    with_scanner=(root / "references/eloquent/slop_scan.py").is_file(),
                )
                for root in roots
            }
            consumers = [inspect_consumer(root, packages[root]) for root in roots]
            stale = [c for c in consumers if c.changed]
            if args.apply:
                for c in stale:
                    output = packages[c.root]
                    update(c.root, output)
                    if inspect_consumer(c.root, output).changed:
                        raise ValueError(f"Incomplete dependency update: {c.root}")
            for c in consumers:
                state = "current" if not c.changed else ("updated" if args.apply else "stale")
                print(f"{state}  {c.root}")
            return int(bool(stale) and not args.apply)
    except (OSError, ValueError, TypeError) as e:
        print(e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
