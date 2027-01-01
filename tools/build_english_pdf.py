"""Build the English print edition in an isolated copy of the reader source."""

import argparse
import base64
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]


def prepare(directory):
    shutil.copytree(ROOT / "en", directory, ignore=shutil.ignore_patterns("_book", ".mdpress", "node_modules"))
    book = json.loads((directory / "book.json").read_text(encoding="utf-8"))
    config = {"book": book, "style": {"theme": "technical", "custom_css": "print.css"}}
    (directory / "book.yaml").write_text(json.dumps(config), encoding="utf-8")
    css = (ROOT / "tools/english-print.css").read_text(encoding="utf-8")
    cover = base64.b64encode((directory / "cover.jpg").read_bytes()).decode("ascii")
    (directory / "print.css").write_text(css.replace("cover.jpg", "data:image/jpeg;base64," + cover), encoding="utf-8")
    # The web cover and download bar would duplicate the printed front matter.
    readme = directory / "README.md"
    lines = readme.read_text(encoding="utf-8").splitlines()
    readme.write_text("\n".join(line for line in lines if not line.startswith(
        ('**[Read online]', '<img src="cover.jpg"'))) + "\n", encoding="utf-8")


def section_headings(text, title):
    """Return the level-2 and level-3 headings that become a page's child bookmarks."""
    # Headings shown inside fenced examples are code, not bookmarks.
    text = re.sub(r"^(```|~~~).*?^\1[ \t]*$", "", text, flags=re.M | re.S)
    return [heading for heading in re.findall(r"^#{2,3} (.+)$", text, re.M) if heading != title]


def expected_bookmarks(directory):
    """Return the contents as nested [title, children]: a page's own headings, then the pages below it."""
    entries = re.findall(r"^( *)- \[(.+?)\]\((.+?\.md)\)$",
                         (directory / "SUMMARY.md").read_text(encoding="utf-8"), re.M)
    root, parents = [], []
    for indent, title, path in entries:
        text = (directory / path).read_text(encoding="utf-8")
        node = [title, [[heading, []] for heading in section_headings(text, title)]]
        parents = [(depth, parent) for depth, parent in parents if depth < len(indent)]
        (parents[-1][1][1] if parents else root).append(node)
        parents.append((len(indent), node))
    return root


def relabel(bookmarks, expected):
    for bookmark, (title, children) in zip(bookmarks, expected, strict=True):
        # mdPress numbers the headings below a numbered page.
        number = re.match(r"(?:\d+\.)+\d+ ", bookmark.title)
        if number and not title.startswith(number[0]):
            title = number[0] + title
        if not bookmark.title.replace(" ", "").startswith("".join(title.split()[:2])[:12]):
            raise ValueError(f"Unexpected bookmark for {title}: {bookmark.title}")
        bookmark.title = title
        relabel(bookmark.children, children)


def restore_bookmarks(pdf, directory):
    # Chromium can drop spaces in wrapped bookmarks. mdPress gives them their
    # nesting and destinations; the manuscript gives them their labels.
    with pdf.open_outline() as outline:
        contents, *pages = outline.root
        contents.title = "Contents"
        relabel(pages, expected_bookmarks(directory))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mdpress", default="mdpress")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--log-dir", type=Path, required=True)
    args = parser.parse_args()
    import pikepdf  # Only the release build needs it; tests import this module without it.

    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp) / "english"
        prepare(directory)
        draft = directory / "draft.pdf"
        subprocess.run([
            sys.executable, ROOT / "tools/build_pdf.py", "--mdpress", args.mdpress,
            "--output", draft, "--log-dir", args.log_dir.resolve(),
        ], cwd=directory, check=True)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with pikepdf.open(draft) as pdf:
            restore_bookmarks(pdf, directory)
            pdf.save(args.output)


if __name__ == "__main__":
    main()
