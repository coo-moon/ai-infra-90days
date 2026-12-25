import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
if (_ROOT / "__init__.py").exists():
    _ROOT = _ROOT.parent
sys.path.insert(0, str(_ROOT))

import contextlib
import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from wordbook.__main__ import main


class CliTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "words.json"

    def run_cli(self, *args: str):
        out = io.StringIO()
        err = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = main(list(args))
            except SystemExit as exc:
                code = exc.code
        return code, out.getvalue(), err.getvalue()

    def add(self, word: str, meaning: str):
        return self.run_cli("--data", str(self.path), "add", word, "--meaning", meaning)

    def test_add_and_list_persist(self) -> None:
        code, out, err = self.add("apple", "苹果")
        self.assertEqual(code, 0, err)
        code, out, err = self.run_cli("--data", str(self.path), "list")
        self.assertEqual(code, 0, err)
        self.assertIn("apple: 苹果", out)
        payload = json.loads(self.path.read_text(encoding="utf-8"))
        self.assertEqual(payload["version"], 1)
        self.assertEqual(payload["words"][0]["word"], "apple")

    def test_duplicate_add_exits_1_and_keeps_meaning(self) -> None:
        self.add("apple", "苹果")
        code, out, err = self.add("APPLE", "苹果派")
        self.assertEqual(code, 1)
        self.assertIn("存在", err)
        payload = json.loads(self.path.read_text(encoding="utf-8"))
        self.assertEqual(payload["words"][0]["meaning"], "苹果")

    def test_empty_word_exits_2(self) -> None:
        code, out, err = self.add("", "x")
        self.assertEqual(code, 2)
        self.assertIn("不能为空", err)

    def test_list_empty_prints_message_and_exits_0(self) -> None:
        code, out, err = self.run_cli("--data", str(self.path), "list")
        self.assertEqual(code, 0)
        self.assertIn("暂无单词", out)

    def test_list_limit_and_sorting(self) -> None:
        self.add("application", "应用程序")
        self.add("apple", "苹果")
        self.add("banana", "香蕉")
        code, out, err = self.run_cli("--data", str(self.path), "list", "--limit", "2")
        self.assertEqual(code, 0, err)
        self.assertEqual(out.splitlines(), ["apple: 苹果", "application: 应用程序"])

    def test_search_by_meaning_is_case_insensitive(self) -> None:
        self.add("Apple", "苹果")
        code, out, err = self.run_cli("--data", str(self.path), "search", "苹果")
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), "apple: 苹果")
        code, out, err = self.run_cli("--data", str(self.path), "search", "ZZZ")
        self.assertEqual(code, 1)
        self.assertIn("未找到", out)

    def test_delete_existing_and_missing(self) -> None:
        self.add("apple", "苹果")
        code, out, err = self.run_cli("--data", str(self.path), "delete", "apple")
        self.assertEqual(code, 0)
        code, out, err = self.run_cli("--data", str(self.path), "delete", "apple")
        self.assertEqual(code, 1)
        self.assertIn("不存在", err)

    def test_stats_with_three_words(self) -> None:
        self.add("apple", "苹果")
        self.add("application", "应用程序")
        self.add("banana", "香蕉")
        code, out, err = self.run_cli("--data", str(self.path), "stats")
        self.assertEqual(code, 0, err)
        self.assertIn("总数：3", out)
        self.assertIn("a: 2", out)
        self.assertIn("b: 1", out)

    def test_export_csv_has_header(self) -> None:
        self.add("apple", "苹果")
        out_path = Path(self.tmp.name) / "out.csv"
        code, out, err = self.run_cli("--data", str(self.path), "export", "--format", "csv", "--out", str(out_path))
        self.assertEqual(code, 0, err)
        self.assertEqual(out_path.read_text(encoding="utf-8").splitlines()[0], "word,meaning,created_at")

    def test_export_json_can_be_loaded(self) -> None:
        self.add("apple", "苹果")
        out_path = Path(self.tmp.name) / "out.json"
        code, out, err = self.run_cli("--data", str(self.path), "export", "--format", "json", "--out", str(out_path))
        self.assertEqual(code, 0, err)
        payload = json.loads(out_path.read_text(encoding="utf-8"))
        self.assertEqual(len(payload["words"]), 1)

    def test_invalid_format_exits_2(self) -> None:
        code, out, err = self.run_cli("--data", str(self.path), "export", "--format", "xml", "--out", "x")
        self.assertEqual(code, 2)
        self.assertIn("invalid choice", err)

    def test_missing_required_argument_exits_2(self) -> None:
        code, out, err = self.run_cli("--data", str(self.path), "add", "--meaning", "x")
        self.assertEqual(code, 2)
        self.assertIn("required", err)

    def test_data_option_after_subcommand_works(self) -> None:
        self.add("apple", "苹果")
        code, out, err = self.run_cli("list", "--data", str(self.path))
        self.assertEqual(code, 0, err)
        self.assertIn("apple: 苹果", out)

    def test_default_data_path_is_created(self) -> None:
        old_cwd = os.getcwd()
        try:
            os.chdir(self.tmp.name)
            code, out, err = self.run_cli("list")
            self.assertEqual(code, 0, err)
            self.assertIn("暂无单词", out)
            self.assertTrue((Path(self.tmp.name) / "data" / "words.json").exists())
        finally:
            os.chdir(old_cwd)

    def test_corrupt_json_exits_2_without_overwrite(self) -> None:
        self.path.write_text("{bad", encoding="utf-8")
        code, out, err = self.run_cli("--data", str(self.path), "list")
        self.assertEqual(code, 2)
        self.assertIn("JSON", err)
        self.assertEqual(self.path.read_text(encoding="utf-8"), "{bad")

    def test_permission_error_exits_2(self) -> None:
        with patch("wordbook.__main__.load_wordbook", side_effect=PermissionError("denied")):
            code, out, err = self.run_cli("--data", str(self.path), "list")
        self.assertEqual(code, 2)
        self.assertIn("权限", err)

    def test_review_answers_are_checked(self) -> None:
        self.add("apple", "苹果")
        with patch("builtins.input", return_value="苹果"):
            code, out, err = self.run_cli("--data", str(self.path), "review", "--count", "1")
        self.assertEqual(code, 0, err)
        self.assertIn("答对了", out)


if __name__ == "__main__":
    unittest.main()
