import importlib.util
import tempfile
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("validate_repo", Path(__file__).parents[1] / "scripts" / "validate_repo.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class ValidatorTests(unittest.TestCase):
    def test_repository_passes(self):
        self.assertEqual([], MODULE.validate())

    def test_detects_broken_link(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            for rel in MODULE.REQUIRED:
                p=root/rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text("required\n")
            cases=root/"case-studies"; cases.mkdir()
            meta="---\ntitle: x\nevidence_class: E1\nstatus: synthetic\nauthorization: synthetic\ndata_handling: none\nstop_condition: stop\n---\n"
            for i in range(6): (cases/f"{i}.md").write_text(meta)
            (root/"README.md").write_text("[missing](nope.md)\n")
            errors=MODULE.validate(root)
            self.assertTrue(any("broken link" in e for e in errors))

    def test_detects_credential_shape(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); root.mkdir(exist_ok=True)
            (root/"sample.md").write_text("ghp_" + "A"*36)
            self.assertTrue(any("credential-like" in e for e in MODULE.validate(root)))

if __name__ == "__main__": unittest.main()
