from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXTBOOK = ROOT / "textbook"
CATALOG = json.loads((ROOT / "website" / "catalog.json").read_text(encoding="utf-8"))


class CatalogTests(unittest.TestCase):
    def test_six_volumes_and_expected_chapter_counts(self) -> None:
        volumes = CATALOG["volumes"]
        self.assertEqual([v["number"] for v in volumes], [1, 2, 3, 4, 5, 6])
        self.assertEqual([len(v["chapters"]) for v in volumes], [8, 9, 9, 8, 6, 13])
        self.assertEqual(sum(len(v["chapters"]) for v in volumes), 53)

    def test_unique_chapter_routes(self) -> None:
        routes = []
        for volume in CATALOG["volumes"]:
            numbers = [chapter["number"] for chapter in volume["chapters"]]
            self.assertEqual(numbers, list(range(1, len(numbers) + 1)))
            for chapter in volume["chapters"]:
                routes.append(
                    f"/{volume['dir']}/{chapter['number']:02d}-{chapter['slug']}"
                )
        self.assertEqual(len(routes), len(set(routes)))

    def test_volume_index_and_chapter_files_exist(self) -> None:
        for volume in CATALOG["volumes"]:
            volume_dir = TEXTBOOK / volume["dir"]
            self.assertTrue((volume_dir / "index.md").is_file(), volume["dir"])
            for chapter in volume["chapters"]:
                path = (
                    volume_dir
                    / f"{chapter['number']:02d}-{chapter['slug']}.md"
                )
                self.assertTrue(path.is_file(), path.relative_to(ROOT))

    def test_chapter_frontmatter_and_status(self) -> None:
        for volume in CATALOG["volumes"]:
            for chapter in volume["chapters"]:
                path = (
                    TEXTBOOK
                    / volume["dir"]
                    / f"{chapter['number']:02d}-{chapter['slug']}.md"
                )
                text = path.read_text(encoding="utf-8")
                self.assertTrue(text.startswith("---\n"), path)
                self.assertIn(f'title: "第 {chapter["number"]} 章 {chapter["title"]}"', text)
                self.assertIn(f"status: {chapter['status']}", text)

    def test_written_chapters_have_eight_modules(self) -> None:
        written_paths = []
        for volume in CATALOG["volumes"]:
            for chapter in volume["chapters"]:
                if chapter["status"] not in {"sample", "draft"}:
                    continue
                path = (
                    TEXTBOOK
                    / volume["dir"]
                    / f"{chapter['number']:02d}-{chapter['slug']}.md"
                )
                written_paths.append(path)
                text = path.read_text(encoding="utf-8")
                for title in [
                    "数学直觉",
                    "可视化理解",
                    "严格数学定义",
                    "逐步数学推导",
                    "可执行实验",
                    "形式化证明",
                    "例题与习题",
                    "原始论文对照",
                ]:
                    self.assertRegex(
                        text,
                        rf"(?m)^## 0[1-8] {re.escape(title)}$",
                        f"{path.relative_to(ROOT)} missing module {title}",
                    )
        self.assertEqual(len(written_paths), 53)

    def test_planned_chapters_are_placeholders(self) -> None:
        for volume in CATALOG["volumes"]:
            for chapter in volume["chapters"]:
                if chapter["status"] != "planned":
                    continue
                path = (
                    TEXTBOOK
                    / volume["dir"]
                    / f"{chapter['number']:02d}-{chapter['slug']}.md"
                )
                text = path.read_text(encoding="utf-8")
                self.assertIn("目录占位（待核）", text)
                self.assertIn("sources: []", text)

    def test_no_placeholder_markers_in_written_chapters(self) -> None:
        for volume in CATALOG["volumes"]:
            for chapter in volume["chapters"]:
                if chapter["status"] == "planned":
                    continue
                path = (
                    TEXTBOOK
                    / volume["dir"]
                    / f"{chapter['number']:02d}-{chapter['slug']}.md"
                )
                text = path.read_text(encoding="utf-8")
                self.assertNotIn("目录占位（待核）", text)
                self.assertNotIn("目录占位", text)


class RepositoryFilesTests(unittest.TestCase):
    def test_required_top_level_files(self) -> None:
        for name in [
            "README.md",
            "LICENSE",
            "LICENSE-CONTENT",
            "NOTICE",
            "CONTRIBUTING.md",
            "CODE_OF_CONDUCT.md",
            "CITATION.cff",
            "CHANGELOG.md",
            "ROADMAP.md",
            "package.json",
            "pnpm-lock.yaml",
        ]:
            self.assertTrue((ROOT / name).is_file(), name)

    def test_required_directories(self) -> None:
        for name in [
            "textbook",
            "sources",
            "experiments",
            "figures",
            "exercises",
            "lean",
            "references",
            "glossary",
            "errata",
            "website",
            "tests",
            "scripts",
        ]:
            self.assertTrue((ROOT / name).is_dir(), name)

    def test_no_third_party_pdf_archived(self) -> None:
        ignored = {
            "node_modules",
            ".git",
            "dist",
            ".vitepress",
            "__pycache__",
            ".venv",
            ".research",
        }
        allowed = {
            Path("textbook/public/downloads/tensor-geometry-cn-preview-v0.1.pdf")
        }
        pdfs = [
            path
            for path in ROOT.rglob("*.pdf")
            if not any(part in ignored for part in path.relative_to(ROOT).parts)
            and path.relative_to(ROOT) not in allowed
        ]
        self.assertEqual(pdfs, [], "Do not commit third-party PDFs without verified permission.")

    def test_interactive_component_source_and_registration(self) -> None:
        component = ROOT / "experiments" / "interactive" / "TensorContractionLab.vue"
        self.assertTrue(component.is_file())
        theme = (ROOT / "website" / ".vitepress" / "theme" / "index.ts").read_text(
            encoding="utf-8"
        )
        self.assertIn("TensorContractionLab", theme)

    def test_vitepress_uses_katex_and_expected_base(self) -> None:
        config = (ROOT / "website" / ".vitepress" / "config.ts").read_text(
            encoding="utf-8"
        )
        self.assertIn("markdown-it-katex", config)
        self.assertIn("base: '/tensor-geometry-cn/'", config)
        self.assertIn("srcDir: '../textbook'", config)


if __name__ == "__main__":
    unittest.main()
