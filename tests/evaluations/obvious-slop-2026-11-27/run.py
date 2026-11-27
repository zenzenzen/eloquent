"""Reproduce the paired editing trial in a new results directory."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import random
import subprocess
import tempfile
import time

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
ARMS = ("baseline", "eloquent")
MODELS = {"writer": "gpt-6.2-sol", "judge": "gpt-6.2-astra"}
SKILL = REPO / "SKILL.md"
PATTERNS = REPO / "references/anti-patterns.md"
PINNED_SKILL = "e9e805fa0626702ebac952d58397ce1c9f86aa49228990782e73c670fdff10ca"
PINNED_PATTERNS = "1b5f2b1726c5afe3131a491a9c06de478570301451b8b1d8846854627f3bcfff"
FLAGS = ("apps", "plugins", "memories", "hooks", "multi_agent", "shell_tool",
         "unified_exec", "image_generation", "view_image", "skill_search")
JUDGE_REQUEST = """You are evaluating finished edits for five independent tasks.
For each case, evaluate each anonymous answer on two independent pass/fail measures.
'cut' measures the case's specified editorial task. 'fidelity' measures the stated
fact, purpose, uncertainty and voice requirements. Use each case's exact rubric;
do not give credit for an omitted requirement by inferring what the editor meant.
Equal results are allowed. Concision alone earns no credit. Use one short exact
contiguous quote from each answer. Explain each judgment briefly; identify omissions
explicitly. Return only a JSON object keyed by case ID, then answer label, then the
four fields cut (boolean), fidelity (boolean), quote (string), reason (string)."""


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def contract():
    if digest(SKILL) != PINNED_SKILL or digest(PATTERNS) != PINNED_PATTERNS:
        raise ValueError("Use the public release files pinned in run.py.")
    paths = (HERE / "cases.json", HERE / "protocol.md", HERE / "run.py", SKILL, PATTERNS)
    return {str(path.relative_to(REPO)): digest(path) for path in paths}


def writer_prompt(case, arm):
    question = case["request"] + "\n\n"
    if "records" in case:
        question += "Records\n" + case["records"] + "\n\n"
    question += "Draft\n" + case["source"]
    if arm == "baseline":
        return question
    return ("<editorial_skill>\n" + SKILL.read_text() + "\n</editorial_skill>\n"
            "<editorial_reference>\n" + PATTERNS.read_text()
            + "\n</editorial_reference>\n\n" + question)


def call_model(role, prompt, answer_path, validate):
    attempts = []
    for attempt in (1, 2):
        started = time.monotonic()
        record = {"started_utc": datetime.now(timezone.utc).isoformat(),
                  "model": MODELS[role], "reasoning_effort": "medium",
                  "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
                  "cli": subprocess.check_output(["codex", "--version"], text=True).strip()}
        try:
            with tempfile.TemporaryDirectory(prefix="editing-trial-") as directory:
                temporary = Path(directory)
                work, profile = temporary / "work", temporary / "profile"
                work.mkdir()
                profile.mkdir()
                auth = Path(os.getenv("CODEX_HOME", Path.home() / ".codex")) / "auth.json"
                (profile / "auth.json").symlink_to(auth.resolve())
                env = {k: v for k, v in os.environ.items()
                       if not k.startswith(("CODEX_", "CLAUDE_CODE_", "CLAUDECODE"))}
                env["CODEX_HOME"] = str(profile)
                answer_file = temporary / "last.txt"
                args = ["codex", "--no-daemon", "-a", "never", "exec", "--ephemeral",
                        "--ignore-user-config", "--ignore-rules", "--skip-git-repo-check",
                        "--json", "-s", "read-only", "-C", str(work), "-m", MODELS[role],
                        "-c", 'model_reasoning_effort="medium"', "-c", 'web_search="disabled"',
                        "-c", "project_doc_max_bytes=0", "--enable", "skip_host_skill_discovery"]
                for flag in FLAGS:
                    args.extend(["--disable", flag])
                args.extend(["-o", str(answer_file), "-"])
                process = subprocess.run(args, input=prompt, env=env, cwd=work,
                                         capture_output=True, text=True, timeout=360)
                events = [json.loads(line) for line in process.stdout.splitlines() if line.startswith("{")]
                turn = next((i for i, e in enumerate(events) if e["type"] == "turn.started"), None)
                done = next((e for e in reversed(events) if e["type"] == "turn.completed"), None)
                if process.returncode or turn is None or done is None or not answer_file.is_file():
                    raise ConnectionError("incomplete CLI turn")
                item_types = [e["item"]["type"] for e in events[turn:] if e["type"] == "item.completed"]
                if set(item_types) - {"reasoning", "agent_message"}:
                    raise RuntimeError("unexpected in-turn item")
                record.update(event_types=item_types, usage=done.get("usage"))
                content = answer_file.read_bytes()
                if not content.strip():
                    raise ValueError("empty final answer")
                try:
                    validate(content.decode())
                except (KeyError, TypeError, ValueError):
                    answer_path.with_suffix(f".invalid-{attempt}.txt").write_bytes(content)
                    raise ValueError("invalid judge output") from None
                answer_path.write_bytes(content)
                record["status"] = "ok"
        except (subprocess.TimeoutExpired, ConnectionError, ValueError) as exc:
            record["status"] = type(exc).__name__
        record["elapsed_seconds"] = round(time.monotonic() - started, 3)
        attempts.append(record)
        dump(answer_path.with_suffix(".metadata.json"), attempts)
        if record["status"] == "ok":
            return
    raise RuntimeError("No valid response after two attempts")


def parse_grades(raw):
    return json.loads(raw.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip())


def judge_input(cases, panel, mapping, results):
    packets = []
    texts = {}
    for case in cases:
        case_id = case["id"]
        answers = {label: (results / "writers" / case_id / (arm + ".txt")).read_text().strip()
                   for label, arm in mapping[panel][case_id].items()}
        packets.append({**case, "answers": answers})
        texts[case_id] = answers

    def validate(raw):
        grades = parse_grades(raw)
        if set(grades) != set(texts):
            raise ValueError("case IDs")
        for case_id, answers in texts.items():
            if set(grades[case_id]) != set(answers):
                raise ValueError("labels")
            for label, answer in answers.items():
                vote = grades[case_id][label]
                if (set(vote) != {"cut", "fidelity", "quote", "reason"}
                        or any(type(vote[k]) is not bool for k in ("cut", "fidelity"))
                        or not isinstance(vote["quote"], str) or not vote["quote"].strip()
                        or vote["quote"] not in answer or not isinstance(vote["reason"], str)
                        or not vote["reason"].strip()):
                    raise ValueError("invalid fields or quote")
    return JUDGE_REQUEST + "\n\n" + json.dumps(packets, ensure_ascii=False), validate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path)
    args = parser.parse_args()
    if contract() != json.loads((HERE / "frozen.json").read_text()):
        raise ValueError("frozen inputs changed")
    cases = json.loads((HERE / "cases.json").read_text())
    results = args.results
    results.mkdir(parents=True, exist_ok=False)
    mapping = {"first": {}, "second": {}}
    rng = random.Random(529817)
    jobs = []
    for i, case in enumerate(cases):
        case_id = case["id"]
        folder = results / "writers" / case_id
        folder.mkdir(parents=True)
        order = list(ARMS)
        rng.shuffle(order)
        mapping["first"][case_id] = dict(zip(("A", "B"), order))
        mapping["second"][case_id] = dict(zip(("C", "D"), reversed(order)))
        for arm in (ARMS if i % 2 == 0 else reversed(ARMS)):
            jobs.append(("writer", writer_prompt(case, arm), folder / (arm + ".txt"), lambda raw: None))
    dump(results / "order-key.json", mapping)
    with ThreadPoolExecutor(max_workers=4) as workers:
        list(workers.map(lambda job: call_model(*job), jobs))
    folder = results / "judges"
    folder.mkdir()
    jobs = []
    for panel in mapping:
        message, validate = judge_input(cases, panel, mapping, results)
        jobs.append(("judge", message, folder / (panel + ".txt"), validate))
    with ThreadPoolExecutor(max_workers=2) as workers:
        list(workers.map(lambda job: call_model(*job), jobs))


if __name__ == "__main__":
    main()
