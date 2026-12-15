"""Build the English print edition in an isolated copy of the reader source."""

import argparse
import base64
import json
from pathlib import Path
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mdpress", default="mdpress")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--log-dir", type=Path, required=True)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp) / "english"
        prepare(directory)
        subprocess.run([
            sys.executable, ROOT / "tools/build_pdf.py", "--mdpress", args.mdpress,
            "--output", args.output.resolve(), "--log-dir", args.log_dir.resolve(),
        ], cwd=directory, check=True)


if __name__ == "__main__":
    main()
