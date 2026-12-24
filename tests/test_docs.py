import importlib.util
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]
spec = importlib.util.spec_from_file_location("build", ROOT / "docs/build.py")
assert spec and spec.loader
site = importlib.util.module_from_spec(spec)
spec.loader.exec_module(site)


class Documentation(unittest.TestCase):
    def test_site_is_up_to_date(self) -> None:
        for name, page in site.build().items():
            with self.subTest(page=name):
                self.assertEqual((ROOT / "docs" / name).read_text(encoding="utf-8"), page, "run docs/build.py")

    def test_markdown_links_point_to_files(self) -> None:
        for document in ROOT.rglob("*.md"):
            if {"assets", "content", ".git"} & set(document.parts):
                continue
            for target in re.findall(r"\]\((?!https?:|#)([^)#\s]+)", document.read_text(encoding="utf-8")):
                with self.subTest(document=str(document.relative_to(ROOT)), target=target):
                    self.assertTrue((document.parent / target).exists())

    def test_referenced_skills_and_commands_exist(self) -> None:
        names = set()
        for folder, meta in site.plugins():
            names |= {f"{meta['name']}:{p.parent.name}" for p in folder.glob("skills/*/SKILL.md")}
            names |= {f"{meta['name']}:{p.stem}" for p in folder.glob("commands/*.md")}
        for document in ROOT.rglob("*.md"):
            for name in re.findall(r"(ddi-os-[a-z]+:[a-z0-9-]+)", document.read_text(encoding="utf-8")):
                with self.subTest(document=str(document.relative_to(ROOT)), name=name):
                    self.assertTrue(name in names or name == "ddi-os-core:ddi-os-kickoff", name)


if __name__ == "__main__":
    unittest.main()
