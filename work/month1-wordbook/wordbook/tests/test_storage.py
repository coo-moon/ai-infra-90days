import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
if (_ROOT / "__init__.py").exists():
    _ROOT = _ROOT.parent
sys.path.insert(0, str(_ROOT))

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from wordbook.models import WordBook
from wordbook.storage import DataError, export_csv, export_json, load_wordbook, save_wordbook


class StorageTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "words.json"

    def test_load_missing_creates_empty_file(self) -> None:
        book = load_wordbook(self.path)
        self.assertEqual(book.words, {})
        payload = json.loads(self.path.read_text(encoding="utf-8"))
        self.assertEqual(payload, {"version": 1, "words": []})

    def test_save_load_round_trip(self) -> None:
        book = WordBook()
        book.add_word("Apple", "苹果")
        save_wordbook(self.path, book)
        loaded = load_wordbook(self.path)
        self.assertEqual(set(loaded.words), {"apple"})
        self.assertEqual(
            loaded.words["apple"].created_at,
            book.words["apple"].created_at,
        )

    def test_corrupt_json_raises_data_error(self) -> None:
        self.path.write_text("{bad", encoding="utf-8")
        with self.assertRaises(DataError):
            load_wordbook(self.path)

    def test_wrong_schema_raises_data_error(self) -> None:
        self.path.write_text(json.dumps({"version": 1, "words": {}}), encoding="utf-8")
        with self.assertRaises(DataError):
            load_wordbook(self.path)

    def test_wrong_version_raises_data_error(self) -> None:
        self.path.write_text(json.dumps({"version": 99, "words": []}), encoding="utf-8")
        with self.assertRaises(DataError):
            load_wordbook(self.path)

    def test_save_atomic_preserves_old_file_when_replace_fails(self) -> None:
        book = WordBook()
        book.add_word("apple", "苹果")
        save_wordbook(self.path, book)
        before = self.path.read_text(encoding="utf-8")
        book.add_word("banana", "香蕉")
        with patch("wordbook.storage.os.replace", side_effect=OSError("replace failed")):
            with self.assertRaises(OSError):
                save_wordbook(self.path, book)
        self.assertEqual(self.path.read_text(encoding="utf-8"), before)
        self.assertEqual(list(Path(self.tmp.name).glob("*.tmp")), [])

    def test_invalid_utf8_raises_data_error(self) -> None:
        self.path.write_bytes(b"\xff\xfe")
        with self.assertRaises(DataError):
            load_wordbook(self.path)

    def test_export_csv_has_header(self) -> None:
        book = WordBook()
        book.add_word("apple", "苹果")
        out = Path(self.tmp.name) / "out.csv"
        export_csv(out, book.words)
        lines = out.read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines[0], "word,meaning,created_at")
        self.assertIn("apple,苹果,", lines[1])

    def test_export_json_can_be_loaded_back(self) -> None:
        book = WordBook()
        book.add_word("apple", "苹果")
        out = Path(self.tmp.name) / "out.json"
        export_json(out, book.words)
        payload = json.loads(out.read_text(encoding="utf-8"))
        self.assertEqual(payload["version"], 1)
        self.assertEqual(len(payload["words"]), 1)
        self.assertEqual(payload["words"][0]["word"], "apple")


if __name__ == "__main__":
    unittest.main()
