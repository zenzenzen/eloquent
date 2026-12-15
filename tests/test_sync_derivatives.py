"""Run with python3 tests/test_sync_derivatives.py."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/sync_derivatives.py"
sys.path.insert(0, str(SCRIPT.parent))
import sync_derivatives as sync


class DependencyTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.repo = self.base / "provider"
        (self.repo / "references").mkdir(parents=True)
        # A pre-texture provider remains reusable after the working checkout advances.
        sections = [f"## {name}\n\nKeep the requested scope.\n" for name in sync.SHARED]
        sections.append("## Provider-only material\n\nExcluded from consumer resources.\n")
        entry = "---\nname: eloquent\nmetadata:\n  revision: \"old\"\n---\n\n" + "\n".join(sections)
        entry = entry.replace("## Review patterns\n", "## Review patterns\n\n[Patterns](references/anti-patterns.md)\n")
        (self.repo / "SKILL.md").write_text(entry)
        (self.repo / "references/anti-patterns.md").write_text("Consult SKILL.md before editing.\n")
        self.root = self.base / "consumer"
        self.root.mkdir()
        self.overlay = self.root / "SKILL.md"
        self.overlay.write_text("---\nname: authorly\n---\nRead [prose](references/eloquent/core.md).\n")
        self.package = sync.shared_files(self.repo)
        self.target = self.root / "references/eloquent"

    def test_shared_rules_and_links(self):
        core = self.package["core.md"].decode()
        self.assertIn("Keep", core)
        self.assertIn("## Unsupported specifics", core)
        self.assertIn("](patterns.md)", core)
        self.assertNotIn("Provider-only material", core)
        self.assertNotIn("references/evidence", core)
        self.assertNotIn("/path/to/", core)
        self.assertIn("[the shared editorial guidance](core.md)", self.package["patterns.md"].decode())

    def test_lean_entry_preserves_frozen_derivative_bytes(self):
        frozen = self.repo / "revisions/2026-12-14/SKILL.before.md"
        frozen.parent.mkdir(parents=True)
        entry = self.repo / "SKILL.md"
        frozen.write_bytes(entry.read_bytes())
        entry.write_text(
            '---\nname: eloquent\nmetadata:\n  revision: "lean"\n'
            '  derivative-source: "revisions/2026-12-14/SKILL.before.md"\n'
            '---\n\n# Lean default\n'
        )
        self.assertEqual(sync.shared_files(self.repo), self.package)

    def add_texture(self):
        p = self.repo / "SKILL.md"
        text = p.read_text().replace('revision: "old"', 'revision: "new"')
        section = (f"## {sync.VOICE_SECTION}\n\n"
                   "For creative prose that benefits from a sound check, "
                   "read [voice texture](references/voice-texture.md).\n\n")
        p.write_text(text.replace("## Editing workflow", section + "## Editing workflow"))
        texture = b"# Sound in prose\r\n\r\nRead a passage aloud when its rhythm matters.\r\n"
        (self.repo / "references" / sync.VOICE_FILE).write_bytes(texture)
        return texture

    def test_texture_projects_verbatim_into_both_existing_package_shapes(self):
        (self.repo / "scripts").mkdir()
        (self.repo / "scripts/slop_scan.py").write_text("def scan(text): return []\n")
        baseline = {name: sync.shared_files(self.repo, with_scanner=name == "personal-editor")
                    for name in ("authorly", "personal-editor")}
        texture = self.add_texture()
        for name, old in baseline.items():
            with self.subTest(name=name):
                root = self.base / name
                root.mkdir()
                (root / "SKILL.md").write_text(f"---\nname: {name}\n---\n[core]({sync.LINK})\n")
                sync.update(root, old)
                self.assertNotIn(sync.VOICE_FILE, old)
                new = sync.shared_files(self.repo, with_scanner=name == "personal-editor")
                core = new["core.md"].decode()
                self.assertIn("For creative prose that benefits from a sound check", core)
                self.assertIn("](voice-texture.md)", core)
                self.assertNotIn("references/voice-texture.md", core)
                self.assertNotIn("Read a passage aloud", core)
                self.assertEqual(new[sync.VOICE_FILE], texture)
                lock = json.loads(new[sync.RECEIPT])
                self.assertEqual(lock["inputs"]["references/voice-texture.md"], sync.digest(texture))
                self.assertEqual(lock["files"][sync.VOICE_FILE], sync.digest(texture))
                self.assertTrue(sync.inspect_consumer(root, new).changed)
                sync.update(root, new)
                self.assertFalse(sync.inspect_consumer(root, new).changed)
                self.assertTrue(sync.inspect_consumer(root, old).changed)
                sync.update(root, old)
                self.assertFalse((root / "references/eloquent" / sync.VOICE_FILE).exists())
                self.assertFalse(sync.inspect_consumer(root, old).changed)

    def test_texture_rejects_broken_link_and_preserves_edited_resource(self):
        self.add_texture()
        ref = self.repo / "references" / sync.VOICE_FILE
        new = sync.shared_files(self.repo)
        sync.update(self.root, new)
        (self.target / sync.VOICE_FILE).write_text("Unreviewed local edit.\n")
        for version in (self.package, new):
            with self.assertRaisesRegex(ValueError, "Local edits"):
                sync.update(self.root, version)
        self.assertEqual((self.target / sync.VOICE_FILE).read_text(), "Unreviewed local edit.\n")
        ref.write_text("[Outside file](other.md)\n")
        with self.assertRaisesRegex(ValueError, "Review dependency reference"):
            sync.shared_files(self.repo)
        ref.unlink()
        with self.assertRaises(FileNotFoundError):
            sync.shared_files(self.repo)
        entry = self.repo / "SKILL.md"
        entry.write_text(entry.read_text().replace("[voice texture](references/voice-texture.md)", "voice texture"))
        with self.assertRaisesRegex(ValueError, "linking to"):
            sync.shared_files(self.repo)

    def test_update_and_resume(self):
        original = self.overlay.read_bytes()
        self.assertTrue(sync.inspect_consumer(self.root, self.package).changed)
        sync.update(self.root, self.package)
        self.assertFalse(sync.inspect_consumer(self.root, self.package).changed)
        p = self.repo / "SKILL.md"
        p.write_text(p.read_text().replace("## The deletion test\n", "## The deletion test\n\nA newly approved shared rule.\n"))
        newer = sync.shared_files(self.repo)
        self.assertNotEqual(self.package["core.md"], newer["core.md"])
        # Interrupt after only core.md is replaced. The old receipt is still present.
        (self.target / "core.md").write_bytes(newer["core.md"])
        self.assertTrue(sync.inspect_consumer(self.root, newer).changed)
        sync.update(self.root, newer)
        self.assertFalse(sync.inspect_consumer(self.root, newer).changed)
        self.assertEqual(self.overlay.read_bytes(), original)

    def test_personal_derivative_upgrades_existing_receipt_with_scanner(self):
        self.overlay.write_text("---\nname: personal-editor\n---\n[core](references/eloquent/core.md)\n")
        sync.update(self.root, self.package)
        self.assertFalse((self.target / "slop_scan.py").exists())
        (self.repo / "scripts").mkdir()
        shutil.copy2(ROOT / "scripts/slop_scan.py", self.repo / "scripts/slop_scan.py")
        upgraded = sync.shared_files(self.repo, with_scanner=True)
        self.assertTrue(sync.inspect_consumer(self.root, upgraded).changed)
        sync.update(self.root, upgraded)
        self.assertFalse(sync.inspect_consumer(self.root, upgraded).changed)
        self.assertEqual((self.target / "slop_scan.py").read_bytes(),
                         (self.repo / "scripts/slop_scan.py").read_bytes())

    def test_tampered_file_and_batch_preflight(self):
        sync.update(self.root, self.package)
        (self.target / "core.md").write_text("Private local changes")
        clean = self.base / "second"
        clean.mkdir()
        shutil.copy2(self.overlay, clean / self.overlay.name)
        run = subprocess.run([sys.executable, str(SCRIPT), "--apply", str(clean), str(self.root)],
                             text=True, capture_output=True)
        self.assertEqual(run.returncode, 2)
        self.assertIn("Local edits", run.stderr)
        self.assertFalse((clean / "references").exists())

    def test_discovery_guard(self):
        self.overlay.write_text("---\nname: eloquent\n---\n[core](references/eloquent/core.md)")
        with self.assertRaises(ValueError):
            sync.inspect_consumer(self.root, self.package)

    def test_check_registry_without_writes(self):
        reg = self.base / "registry.json"
        reg.write_text(json.dumps([str(self.root)]))
        args = [sys.executable, str(SCRIPT), "--registry", str(reg)]
        check = subprocess.run(args, capture_output=True, text=True)
        self.assertEqual(check.returncode, 1)
        self.assertFalse((self.root / "references").exists())
        subprocess.run(args + ["--apply"], capture_output=True, check=True)
        subprocess.run(args + ["--check"], capture_output=True, check=True)

    def test_unrecognized_source_link(self):
        p = self.repo / "SKILL.md"
        p.write_text(p.read_text().replace("## The deletion test\n", "## The deletion test\n\n[private](unreviewed.md)\n"))
        with self.assertRaisesRegex(ValueError, "Review dependency reference"):
            sync.shared_files(self.repo)


if __name__ == "__main__":
    unittest.main()
