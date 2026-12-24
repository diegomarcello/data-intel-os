import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HOOK = Path(__file__).parents[1] / "plugins/ddi-os-core/hooks/require_kickoff.py"


def run(agent: str, cwd: str) -> int:
    event = {"tool_input": {"subagent_type": agent}, "cwd": cwd}
    return subprocess.run(
        [sys.executable, "-I", str(HOOK)], input=json.dumps(event), text=True, capture_output=True
    ).returncode


class RequireKickoff(unittest.TestCase):
    def setUp(self) -> None:
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)

    def write(self, status: str) -> None:
        docs = Path(self.dir.name, "claude-docs")
        docs.mkdir(exist_ok=True)
        (docs / "PROJECT.md").write_text(f"---\nstatus: {status} # draft | confirmed\n---\n")

    def test_blocks_without_documents(self) -> None:
        self.assertEqual(run("ddi-os-quality:ddi-os-eval-engineer", self.dir.name), 2)

    def test_blocks_draft(self) -> None:
        self.write("draft")
        self.assertEqual(run("ddi-os-quality:ddi-os-eval-engineer", self.dir.name), 2)

    def test_allows_confirmed_from_subfolder(self) -> None:
        self.write("confirmed")
        sub = Path(self.dir.name, "src")
        sub.mkdir()
        self.assertEqual(run("ddi-os-quality:ddi-os-eval-engineer", str(sub)), 0)

    def test_allows_kickoff_and_other_agents(self) -> None:
        self.assertEqual(run("ddi-os-core:ddi-os-kickoff", self.dir.name), 0)
        self.assertEqual(run("Explore", self.dir.name), 0)


if __name__ == "__main__":
    unittest.main()
