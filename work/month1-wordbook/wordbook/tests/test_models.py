import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
if (_ROOT / "__init__.py").exists():
    _ROOT = _ROOT.parent
sys.path.insert(0, str(_ROOT))

import unittest
from datetime import datetime

from wordbook.models import ValidationError, Word, WordBook


class WordBookTests(unittest.TestCase):
    def setUp(self) -> None:
        self.book = WordBook()
        self.book.add_word("apple", "苹果")
        self.book.add_word("application", "应用程序")
        self.book.add_word("banana", "香蕉")

    def test_add_word_returns_true_and_adds(self) -> None:
        self.assertTrue(self.book.add_word("Cherry", "樱桃"))
        self.assertIn("cherry", self.book.words)

    def test_add_duplicate_returns_false_without_overwrite(self) -> None:
        old = self.book.words["apple"]
        self.assertFalse(self.book.add_word("APPLE", "苹果公司"))
        self.assertIs(self.book.words["apple"], old)
        self.assertEqual(self.book.words["apple"].meaning, "苹果")

    def test_add_empty_word_raises_validation_error(self) -> None:
        with self.assertRaises(ValidationError):
            self.book.add_word("   ", "x")

    def test_list_words_is_sorted_and_limit_works(self) -> None:
        self.assertEqual(
            [item.word for item in self.book.list_words()],
            ["apple", "application", "banana"],
        )
        self.assertEqual(
            [item.word for item in self.book.list_words(2)],
            ["apple", "application"],
        )
        self.assertEqual(self.book.list_words(0), [])

    def test_list_words_with_huge_limit_does_not_raise(self) -> None:
        self.assertEqual(len(self.book.list_words(999)), 3)

    def test_search_is_case_insensitive_in_word(self) -> None:
        self.assertEqual(
            [item.word for item in self.book.search("APP")],
            ["apple", "application"],
        )

    def test_search_finds_meaning(self) -> None:
        self.assertEqual([item.word for item in self.book.search("香蕉")], ["banana"])

    def test_search_no_match_returns_empty_list(self) -> None:
        self.assertEqual(self.book.search("zzz"), [])

    def test_delete_word_returns_true(self) -> None:
        self.assertTrue(self.book.delete_word("APPLE"))
        self.assertNotIn("apple", self.book.words)

    def test_delete_missing_word_returns_false(self) -> None:
        self.assertFalse(self.book.delete_word("missing"))
        self.assertEqual(len(self.book.words), 3)

    def test_stats_total_and_letter_counts(self) -> None:
        stats = self.book.stats()
        self.assertEqual(stats.total, 3)
        self.assertEqual(stats.letter_counts, {"a": 2, "b": 1})
        self.assertEqual(len(stats.recent), 3)

    def test_stats_recent_is_desc_by_time(self) -> None:
        self.book.words["apple"].created_at = datetime.now()
        self.book.words["banana"].created_at = datetime(2020, 1, 1)
        self.book.words["application"].created_at = datetime(2021, 1, 1)
        recent = self.book.stats().recent
        self.assertEqual(
            [item.word for item in recent],
            ["apple", "application", "banana"],
        )

    def test_pick_review_words_has_no_duplicates(self) -> None:
        self.assertEqual(len(self.book.pick_review_words(2)), 2)
        self.assertEqual(len(self.book.pick_review_words(100)), 3)

    def test_word_dict_round_trip(self) -> None:
        word = Word("apple", "苹果", datetime(2026, 12, 21, 10, 30, 15))
        restored = Word.from_dict(word.to_dict())
        self.assertEqual(restored, word)


if __name__ == "__main__":
    unittest.main()
