import pathlib
import re
import unittest

WORKFLOWS_DIR = pathlib.Path(__file__).resolve().parent.parent / ".github" / "workflows"
USES_RE = re.compile(r"^\s*(?:-\s*)?uses:\s*(\S+)", re.MULTILINE)
PINNED_RE = re.compile(r"^[\w.-]+/[\w./-]+@[0-9a-f]{40}$")


class WorkflowActionPinTest(unittest.TestCase):
    def test_every_action_is_pinned_to_a_commit_sha(self):
        workflows = sorted(WORKFLOWS_DIR.glob("*.y*ml"))
        self.assertTrue(workflows, "no workflow files found")
        unpinned = []
        for workflow in workflows:
            for ref in USES_RE.findall(workflow.read_text()):
                if ref.startswith("./"):
                    continue  # local actions live in this repository
                if not PINNED_RE.match(ref):
                    unpinned.append(f"{workflow.name}: {ref}")
        self.assertEqual(unpinned, [], "pin third-party actions to a full commit SHA")


if __name__ == "__main__":
    unittest.main()
