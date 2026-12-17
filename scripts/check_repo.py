#!/usr/bin/env python3
"""Consistency checks for the tensor-geometry-cn repository.

Checks:
* catalog structure and chapter files;
* placeholder vs. sample chapter status;
* required documentation and source directories;
* no third-party PDFs accidentally archived;
* basic tests/experiment entry points.

Run:
    python scripts/check_repo.py
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXTBOOK = ROOT / "textbook"

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "LICENSE-CONTENT",
    "NOTICE",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "CITATION.cff",
    "CHANGELOG.md",
    "ROADMAP.md",
    "package.json",
    "pnpm-lock.yaml",
    "website/catalog.json",
    "website/.vitepress/config.ts",
    "website/.vitepress/theme/index.ts",
    "sources/references.bib",
    "glossary/terms.yaml",
    "lean/TensorGeometry/Basic.lean",
    "experiments/interactive/TensorContractionLab.vue",
    "experiments/python/tensor_basics.py",
    "experiments/python/tensor_contraction.py",
]

REQUIRED_DIRS = [
    "textbook/00-introduction",
    "textbook/01-tensor-spectrum",
    "textbook/02-euclidean-tensor-geometry",
    "textbook/03-arithmetic-tensor-geometry",
    "textbook/04-adelic-comparison",
    "textbook/05-simultaneous-comparison",
    "textbook/06-applications",
    "sources/official-papers",
    "sources/textbooks",
    "sources/tutorials",
    "sources/classical-references",
    "sources/community-reviews",
    "sources/videos",
    "experiments/interactive",
    "experiments/python",
    "lean",
    "figures",
    "exercises",
    "references",
    "glossary",
    "errata",
    "website",
    "tests",
    "scripts",
    ".github/workflows",
]

MODULES = [
    "数学直觉",
    "可视化理解",
    "严格数学定义",
    "逐步数学推导",
    "可执行实验",
    "形式化证明",
    "例题与习题",
    "原始论文对照",
]


def fail(message: str) -> None:
    print(f"[FAIL] {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    for name in REQUIRED_FILES:
        if not (ROOT / name).is_file():
            fail(f"missing required file: {name}")
    for name in REQUIRED_DIRS:
        if not (ROOT / name).is_dir():
            fail(f"missing required directory: {name}")

    catalog = json.loads((ROOT / "website" / "catalog.json").read_text(encoding="utf-8"))
    volumes = catalog.get("volumes", [])
    if len(volumes) != 6:
        fail(f"expected 6 volumes, found {len(volumes)}")
    total = 0
    samples = []
    routes: set[str] = set()
    for volume in volumes:
        volume_dir = TEXTBOOK / volume["dir"]
        if not (volume_dir / "index.md").is_file():
            fail(f"missing volume index: {volume['dir']}")
        numbers = [chapter["number"] for chapter in volume["chapters"]]
        if numbers != list(range(1, len(numbers) + 1)):
            fail(f"chapter numbers are not consecutive in {volume['dir']}")
        for chapter in volume["chapters"]:
            route = f"/{volume['dir']}/{chapter['number']:02d}-{chapter['slug']}"
            if route in routes:
                fail(f"duplicate route: {route}")
            routes.add(route)
            path = (
                TEXTBOOK
                / volume["dir"]
                / f"{chapter['number']:02d}-{chapter['slug']}.md"
            )
            if not path.is_file():
                fail(f"missing chapter file: {path.relative_to(ROOT)}")
            text = path.read_text(encoding="utf-8")
            if not text.startswith("---\n"):
                fail(f"missing frontmatter: {path.relative_to(ROOT)}")
            if f'title: "第 {chapter["number"]} 章 {chapter["title"]}"' not in text:
                fail(f"frontmatter title mismatch: {path.relative_to(ROOT)}")
            if f"status: {chapter['status']}" not in text:
                fail(f"frontmatter status mismatch: {path.relative_to(ROOT)}")
            if chapter["status"] in {"sample", "draft"}:
                samples.append(path)
                for module in MODULES:
                    if not re.search(rf"(?m)^## 0[1-8] {re.escape(module)}$", text):
                        fail(f"written chapter missing module '{module}': {path.relative_to(ROOT)}")
                if "目录占位" in text:
                    fail(f"written chapter still has placeholder text: {path.relative_to(ROOT)}")
            elif chapter["status"] == "planned":
                if "目录占位（待核）" not in text:
                    fail(f"planned chapter missing placeholder marker: {path.relative_to(ROOT)}")
            total += 1

    # No PDFs under version control; the check is against the working tree only.
    allowed_pdfs = {
        Path("textbook/public/downloads/tensor-geometry-cn-preview-v0.1.pdf")
    }
    pdfs = [
        path
        for path in ROOT.rglob("*.pdf")
        if ".git" not in path.parts
        and "node_modules" not in path.parts
        and ".vitepress" not in path.parts
        and "dist" not in path.parts
        and ".research" not in path.parts
        and path.relative_to(ROOT) not in allowed_pdfs
    ]
    if pdfs:
        fail(
            "third-party PDFs found in working tree (license check required): "
            + ", ".join(str(p) for p in pdfs[:5])
        )

    # Python files must at least compile.
    for path in [*ROOT.glob("scripts/*.py"), *ROOT.glob("experiments/python/*.py"), *ROOT.glob("tests/*.py")]:
        subprocess.run([sys.executable, "-m", "py_compile", str(path)], check=True)

    print("tensor-geometry-cn repository check")
    print(f"  volumes: {len(volumes)}")
    print(f"  chapters: {total}")
    written = sum(1 for v in volumes for c in v["chapters"] if c["status"] in {"sample", "draft"})
    print(f"  written chapters: {written} (sample/draft)")
    print(f"  planned chapters: {total - written}")
    print("  placeholders and frontmatter: OK")
    print("  required structure: OK")
    print("  no PDFs archived: OK")
    print("  Python syntax: OK")


if __name__ == "__main__":
    main()
