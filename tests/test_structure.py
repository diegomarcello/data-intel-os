import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]
MARKET = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
PLUGINS = sorted(ROOT / p["source"] for p in MARKET["plugins"])


class Structure(unittest.TestCase):
    def test_marketplace_lists_every_plugin_with_one_version(self) -> None:
        found = sorted(p.parents[1] for p in ROOT.glob("**/.claude-plugin/plugin.json"))
        self.assertEqual(found, PLUGINS)
        versions = {json.loads((p / ".claude-plugin/plugin.json").read_text())["version"] for p in PLUGINS}
        self.assertEqual(len(versions), 1, versions)

    def test_agents_are_prefixed_and_their_skills_exist(self) -> None:
        for agent in ROOT.glob("*/agents/*.md"):
            with self.subTest(agent=agent.name):
                self.assertTrue(agent.name.startswith("ddi-os-"))
                used = re.search(r"## Skills used\n\n(.*?)\n\n## ", agent.read_text(), re.S)
                for skill in re.findall(r"^- `([\w-]+)`", used[1] if used else "", re.M):
                    self.assertTrue((agent.parents[1] / "skills" / skill / "SKILL.md").is_file(), skill)

    def test_skill_assets_exist(self) -> None:
        for skill in ROOT.glob("*/skills/*/SKILL.md"):
            for asset in re.findall(r"`assets/([\w.*-]+)`", skill.read_text()):
                with self.subTest(skill=skill.parent.name):
                    self.assertTrue((skill.parent / "assets" / asset).is_file(), asset)


if __name__ == "__main__":
    unittest.main()
