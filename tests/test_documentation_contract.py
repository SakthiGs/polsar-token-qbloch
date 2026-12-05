"""Check that the README architecture stays aligned with verified code contracts."""
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]

class DocumentationContract(unittest.TestCase):
    def test_main_architecture_is_present(self):
        readme=(ROOT/"README.md").read_text(encoding="utf-8")
        for item in ("mermaid","PauliYOLOv8n","36 patches","8D","12D","20D",
                     "Rz–Ry–Rz","CNOT","10,547","10,629","18"):
            self.assertIn(item,readme)
        self.assertIn("not",readme.lower())
        self.assertIn("simulated",readme.lower())

    def test_release_gate_separates_visibility_from_clearance(self):
        release=(ROOT/"docs"/"RELEASE_READINESS.md").read_text(encoding="utf-8")
        readme=(ROOT/"README.md").read_text(encoding="utf-8")
        self.assertRegex(release, r"GitHub reports (PUBLIC|PRIVATE)\b")
        self.assertIn("Formal software release and rights clearance remain pending.", release)
        self.assertIn("- [ ] Establish author/coauthor/institutional IP-owner permission", release)
        self.assertIn("- [ ] Verify FPSD rights", release)
        self.assertIn("- [ ] Reconstruct the full original FPSD source-image pipeline", release)
        self.assertIn("not currently offered as open-source licensed code", readme)
        self.assertIn("Public visibility does not grant a software reuse license", readme)

if __name__=="__main__":
    unittest.main()
