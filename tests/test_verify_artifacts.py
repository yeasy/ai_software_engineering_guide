import importlib.util
import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
VERIFIER_PATH = ROOT / "tools" / "verify_artifacts.py"
TITLE = "AI 时代的软件工程"


def load_verifier():
    if not VERIFIER_PATH.is_file():
        raise AssertionError("tools/verify_artifacts.py must exist")
    spec = importlib.util.spec_from_file_location("verify_artifacts", VERIFIER_PATH)
    if spec is None or spec.loader is None:
        raise AssertionError("tools/verify_artifacts.py must be importable")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ArtifactVerifierTests(unittest.TestCase):
    def test_html_requires_a_nonempty_file_with_the_exact_title(self):
        verifier = load_verifier()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            html = root / "book.html"
            html.write_text(
                f"<!doctype html><html><head><title>{TITLE}</title></head><body>book</body></html>",
                encoding="utf-8",
            )
            verifier.verify_html(html, TITLE)

            html.write_text("<title>Wrong book</title>", encoding="utf-8")
            with self.assertRaises(verifier.ArtifactVerificationError):
                verifier.verify_html(html, TITLE)

            html.write_text("", encoding="utf-8")
            with self.assertRaises(verifier.ArtifactVerificationError):
                verifier.verify_html(html, TITLE)

    def test_pdf_requires_signature_and_exact_metadata_or_visible_title(self):
        verifier = load_verifier()
        with tempfile.TemporaryDirectory() as directory:
            pdf = Path(directory) / "book.pdf"
            pdf.write_bytes(b"%PDF-1.4\nfixture")
            with patch.object(verifier.shutil, "which", return_value="/usr/bin/tool"), patch.object(
                verifier,
                "command_output",
                return_value=f"Title: {TITLE}\n",
            ):
                verifier.verify_pdf(pdf, TITLE)

            pdf.write_bytes(b"not a pdf")
            with self.assertRaises(verifier.ArtifactVerificationError):
                verifier.verify_pdf(pdf, TITLE)

    def test_english_cover_must_be_present_and_match_the_source(self):
        verifier = load_verifier()
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "cover.jpg"
            source.write_bytes(b"English cover")
            for embedded in (None, b"Chinese cover", source.read_bytes()):
                def extract(command):
                    self.assertEqual(command[:6], ["pdfimages", "-f", "1", "-l", "1", "-j"])
                    if embedded:
                        Path(command[-1] + "-000.jpg").write_bytes(embedded)

                with patch.object(verifier, "command_output", side_effect=extract):
                    if embedded == source.read_bytes():
                        verifier.verify_cover(Path("en.pdf"), source)
                    else:
                        with self.assertRaisesRegex(verifier.ArtifactVerificationError, "first page"):
                            verifier.verify_cover(Path("en.pdf"), source)

    def test_tables_must_stay_on_the_page_with_their_caption(self):
        verifier = load_verifier()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "SUMMARY.md").write_text("- [章](a.md)\n", encoding="utf-8")
            (root / "a.md").write_text(
                "见表 1-1。\n\n*表 1-1 风险*\n\n| 等级 | 要求 |\n| --- | --- |\n"
                "| 低 | 运行 `test` |\n| 高 | **独立**复核 |\n", encoding="utf-8")
            together = "见表 1-1。\f表 1-1 风险\n等级\n要求\n低\n运行 test\n高\n独立复\n核"
            with patch.object(verifier, "command_output", return_value=together):
                verifier.verify_tables(Path("book.pdf"), root)
            split = together.replace("\n高", "\f等级\n要求\n高")
            with patch.object(verifier, "command_output", return_value=split):
                with self.assertRaisesRegex(verifier.ArtifactVerificationError, "表1-1风险"):
                    verifier.verify_tables(Path("book.pdf"), root)

    def test_every_numbered_table_is_checked(self):
        verifier = load_verifier()
        chinese, english = (verifier.captioned_tables(path) for path in (ROOT, ROOT / "en"))
        self.assertGreater(len(chinese), 0)
        self.assertEqual([len(rows) for _, rows in chinese], [len(rows) for _, rows in english])

    def test_chinese_pdf_must_use_the_bundled_fonts(self):
        verifier = load_verifier()
        with patch.object(verifier, "command_output", return_value="AAAAAA+MDPressSerifSC-Regular"):
            verifier.verify_fonts(Path("book.pdf"))
        with patch.object(verifier, "command_output", return_value="AAAAAA+PingFangSC-Regular"):
            with self.assertRaises(verifier.ArtifactVerificationError):
                verifier.verify_fonts(Path("book.pdf"))

    def test_both_pdf_titles_and_html_share_one_verified_manifest(self):
        verifier = load_verifier()
        english_title = json.loads((ROOT / "en/book.json").read_text(encoding="utf-8"))["title"]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            pdf, english, html = root / "book.pdf", root / "book-en.pdf", root / "book.html"
            manifest = root / "SHA256SUMS"
            for path in (pdf, english):
                path.write_bytes(b"%PDF-1.4\nfixture")
            html.write_text(f"<title>{TITLE}</title>", encoding="utf-8")
            argv = [
                "verify_artifacts.py", "--title", TITLE, "--pdf", str(pdf),
                "--english-pdf", str(english), "--html", str(html), "--checksums", str(manifest),
            ]
            with (
                patch("sys.argv", argv),
                patch.object(verifier.shutil, "which", return_value="/usr/bin/tool"),
                patch.object(verifier, "command_output") as output,
                patch.object(verifier, "verify_cover") as cover,
                patch.object(verifier, "verify_fonts") as fonts,
                patch.object(verifier, "verify_tables") as tables,
            ):
                output.return_value = f"Title: {TITLE}"
                with redirect_stderr(io.StringIO()) as err:
                    self.assertEqual(verifier.main(), 1)
                    self.assertIn("PDF title mismatch", err.getvalue())
                    self.assertFalse(manifest.exists())

                output.side_effect = [f"Title: {TITLE}", f"Title: {english_title}"]
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(verifier.main(), 0)
                    cover.assert_called_once_with(english, ROOT / "en/cover.jpg")
                    fonts.assert_called_with(pdf)
                    self.assertEqual([call.args for call in tables.call_args_list[-2:]],
                                     [(pdf, ROOT), (english, ROOT / "en")])
                self.assertEqual(
                    {line.split("  ")[1] for line in manifest.read_text(encoding="utf-8").splitlines()},
                    {pdf.name, english.name, html.name},
                )
                english.write_bytes(b"changed")
                with self.assertRaises(verifier.ArtifactVerificationError):
                    verifier.verify_checksums(manifest)

    def test_checksum_manifest_is_sorted_portable_and_revalidated(self):
        verifier = load_verifier()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            pdf = root / "book.pdf"
            html = root / "book.html"
            manifest = root / "SHA256SUMS"
            pdf.write_bytes(b"pdf")
            html.write_bytes(b"html")

            verifier.write_checksums([pdf, html], manifest)
            lines = manifest.read_text(encoding="utf-8").splitlines()
            self.assertEqual([line.split("  ", 1)[1] for line in lines], ["book.html", "book.pdf"])
            verifier.verify_checksums(manifest)

            pdf.write_bytes(b"changed")
            with self.assertRaises(verifier.ArtifactVerificationError):
                verifier.verify_checksums(manifest)


if __name__ == "__main__":
    unittest.main()
