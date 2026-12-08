import importlib.util
import sqlite3
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "audit_source_corpus.py"
spec = importlib.util.spec_from_file_location("udi_audit_source_corpus", SCRIPT)
auditor = importlib.util.module_from_spec(spec)
spec.loader.exec_module(auditor)


class AuditSourceCorpusTests(unittest.TestCase):
    def _fixture(self, root: Path):
        (root / "research" / "notes").mkdir(parents=True)
        (root / "research" / "generated").mkdir(parents=True)
        curated = root / "research" / "notes" / "CHAPTER-LOCATOR-REGISTER.md"
        curated.write_text("# Curated locators\nManual EPUB and PDF locators must survive.\n")
        with zipfile.ZipFile(root / "sample.epub", "w") as archive:
            archive.writestr("mimetype", "application/epub+zip")
        (root / "sample.txt").write_text("fixture extraction")
        db_path = root / "fixture.sqlite3"
        db = sqlite3.connect(db_path)
        db.execute("CREATE TABLE sources (source TEXT, format TEXT, text_file TEXT, words INTEGER)")
        db.execute("CREATE TABLE passages (source TEXT, locator TEXT, content TEXT)")
        db.execute("INSERT INTO sources VALUES (?, ?, ?, ?)", ("sample.epub", "EPUB", "sample.txt", 3))
        db.execute("INSERT INTO passages VALUES (?, ?, ?)", ("sample.epub", "section 1", "fixture passage"))
        db.commit()
        db.close()
        return curated, db_path

    def test_default_output_is_separate_from_curated_register(self):
        self.assertNotEqual(auditor.DEFAULT_OUTPUT.resolve(), auditor.CURATED_REGISTER.resolve())
        self.assertEqual(auditor.DEFAULT_OUTPUT.name, "SOURCE-CORPUS-AUDIT.md")

    def test_default_run_preserves_curated_register(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            curated, db_path = self._fixture(root)
            before = curated.read_bytes()
            generated = root / "research" / "generated" / "SOURCE-CORPUS-AUDIT.md"
            with patch.object(auditor, "ROOT", root), patch.object(auditor, "DB", db_path), patch.object(
                auditor, "DEFAULT_OUTPUT", generated
            ), patch.object(auditor, "CURATED_REGISTER", curated), patch("sys.argv", [str(SCRIPT)]):
                self.assertEqual(auditor.main(), 0)
            self.assertTrue(generated.exists())
            self.assertIn("sample.epub", generated.read_text())
            self.assertEqual(curated.read_bytes(), before)

    def test_database_connection_is_closed_after_successful_audit(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _, db_path = self._fixture(root)
            generated = root / "research" / "generated" / "SOURCE-CORPUS-AUDIT.md"
            real_connect = sqlite3.connect
            state = {"closed": False}

            class ConnectionProxy:
                def __init__(self, connection):
                    self.connection = connection

                def execute(self, *args, **kwargs):
                    return self.connection.execute(*args, **kwargs)

                def close(self):
                    state["closed"] = True
                    self.connection.close()

            with patch.object(auditor, "ROOT", root), patch.object(auditor, "DB", db_path), patch.object(
                auditor, "DEFAULT_OUTPUT", generated
            ), patch.object(auditor, "CURATED_REGISTER", root / "research" / "notes" / "CHAPTER-LOCATOR-REGISTER.md"), patch(
                "sys.argv", [str(SCRIPT)]
            ), patch.object(auditor.sqlite3, "connect", side_effect=lambda *a, **kw: ConnectionProxy(real_connect(*a, **kw))):
                self.assertEqual(auditor.main(), 0)
            self.assertTrue(state["closed"], "audit must close its SQLite connection")

    def test_explicit_curated_register_path_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            curated, db_path = self._fixture(root)
            before = curated.read_bytes()
            with patch.object(auditor, "ROOT", root), patch.object(auditor, "DB", db_path), patch.object(
                auditor, "CURATED_REGISTER", curated
            ), patch("sys.argv", [str(SCRIPT), "--output", str(curated)]):
                with self.assertRaises(SystemExit) as error:
                    auditor.main()
            self.assertIn("Refusing to write generated audit output", str(error.exception))
            self.assertEqual(curated.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
