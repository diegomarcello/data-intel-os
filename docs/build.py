#!/usr/bin/env python3
"""Build the documentation site: docs/content/*.md -> docs/*.html.

Standard library only. The catalog and the workflows are read from the
repository, so run this again after changing plugins:  python3 docs/build.py
"""
import html
import json
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parent
ROOT = DOCS.parent
REPOSITORY = "https://github.com/diegomarcello/data-intel-os"

# file name and menu label, in reading order
PAGES = (
    ("index", "Overview"),
    ("how-it-works", "How it works"),
    ("getting-started", "Getting started"),
    ("daily-use", "Daily use"),
    ("workflows", "Workflows"),
    ("plugins", "Plugins"),
    ("connectors", "Connectors"),
    ("governance", "Governance"),
)


def inline(text: str) -> str:
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"\[([^\]]+)\]\(([^)\s\"]+)\)", r'<a href="\2">\1</a>', text)


def table(rows: list[str]) -> str:
    cells = [[inline(c.strip()) for c in row.strip("|").split("|")] for row in rows]
    head = "".join(f'<th scope="col">{c}</th>' for c in cells[0])
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in cells[2:])
    return f'<div class="table" tabindex="0"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def markdown(source: str) -> str:
    out, lines, i = [], source.splitlines(), 0

    def take(pattern: str) -> list[str]:
        nonlocal i
        found = []
        while i < len(lines) and re.match(pattern, lines[i]):
            found.append(lines[i])
            i += 1
        return found

    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            i += 1
            code = take(r"(?!```)")
            i += 1
            out.append('<div class="code"><pre tabindex="0"><code>' + html.escape("\n".join(code))
                       + '</code></pre><button type="button" class="btn tonal copy">Copy</button></div>')
        elif match := re.match(r"(#{1,3}) (.*)", line):
            level = len(match[1])
            out.append(f"<h{level}>{inline(match[2])}</h{level}>")
            i += 1
        elif line.startswith("|"):
            out.append(table(take(r"\|")))
        elif line.startswith("- "):
            out.append("<ul>" + "".join(f"<li>{inline(x[2:])}</li>" for x in take(r"- ")) + "</ul>")
        elif re.match(r"\d+\. ", line):
            out.append("<ol>" + "".join(f"<li>{inline(x.split('. ', 1)[1])}</li>" for x in take(r"\d+\. ")) + "</ol>")
        elif line.startswith("> "):
            out.append('<p class="note">' + inline(" ".join(x[2:] for x in take(r"> "))) + "</p>")
        elif not line.strip():
            i += 1
        else:
            out.append(f"<p>{inline(line)}</p>")
            i += 1
    return "\n".join(out)


def plugins() -> list[tuple[Path, dict]]:
    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
    folders = [ROOT / p["source"] for p in market["plugins"]]
    return [(f, json.loads((f / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))) for f in folders]


def catalog() -> str:
    parts = []
    for folder, meta in plugins():
        if (folder / ".mcp.json").exists():
            continue
        skills = sorted(p.parent.name for p in folder.glob("skills/*/SKILL.md"))
        agents = sorted(p.stem for p in folder.glob("agents/*.md"))
        parts.append(f"## {meta['name']}\n\n{meta['description']} [Folder]({REPOSITORY}/tree/main/{folder.name})\n\n"
                     f"- Agents: {', '.join(f'`{a}`' for a in agents) or 'none'}\n"
                     f"- Skills: {', '.join(f'`{s}`' for s in skills)}\n")
    return "\n".join(parts)


def connectors() -> str:
    parts = []
    for folder, meta in plugins():
        if (folder / ".mcp.json").exists():
            readme = (folder / "README.md").read_text(encoding="utf-8")
            setup = readme.split("## Setup and safety", 1)[1].strip()
            parts.append(f"## {meta['name']}\n\n{meta['description'].removeprefix('Connector: ')}\n\n{setup}\n")
    return "\n".join(parts)


def workflows() -> str:
    files = sorted((ROOT / "orchestration/workflows").glob("*.md"))
    return "\n".join("#" + f.read_text(encoding="utf-8") for f in files)


GENERATED = {"{{catalog}}": catalog, "{{connectors}}": connectors, "{{workflows}}": workflows}


def render(index: int) -> str:
    slug, label = PAGES[index]
    source = (DOCS / "content" / f"{slug}.md").read_text(encoding="utf-8")
    for marker, build in GENERATED.items():
        if marker in source:
            source = source.replace(marker, build())
    nav = "".join(
        f'<a href="{s}.html"{" aria-current=\"page\"" if s == slug else ""}>{t}</a>' for s, t in PAGES)
    pager = "".join(
        f'<a class="btn outlined" href="{PAGES[j][0]}.html">{word}: {PAGES[j][1]}</a>'
        for j, word in ((index - 1, "Previous"), (index + 1, "Next")) if 0 <= j < len(PAGES))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{label} · data-intel-os</title>
<meta name="description" content="Claude Code plugins for machine learning and intelligent solutions.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&family=Roboto+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="assets/tokens.css">
<link rel="stylesheet" href="assets/style.css">
</head>
<body class="md-body-medium">
<a class="skip" href="#main">Skip to content</a>
<header class="bar"><a class="brand md-title-large" href="index.html"><span class="logo" aria-hidden="true">d</span>data-intel-os</a>
<nav aria-label="Documentation">{nav}</nav>
<button type="button" class="btn outlined" id="theme">Toggle theme</button></header>
<main id="main" tabindex="-1">
{markdown(source)}
<nav class="pager" aria-label="Pages">{pager}</nav>
</main>
<footer><a href="{REPOSITORY}">data-intel-os on GitHub</a></footer>
<script src="assets/site.js"></script>
</body>
</html>
"""


def build() -> dict[str, str]:
    return {f"{slug}.html": render(i) for i, (slug, _) in enumerate(PAGES)}


if __name__ == "__main__":
    for name, page in build().items():
        (DOCS / name).write_text(page, encoding="utf-8")
    print(f"{len(PAGES)} pages built")
