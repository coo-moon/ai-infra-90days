from __future__ import annotations

import random
from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum

from dataclasses_json import DataClassJsonMixin, config


class ValidationError(ValueError):
    """用户输入不合法（例如空单词）。"""


class ExportFormat(Enum):
    CSV = "csv"
    JSON = "json"


@dataclass
class Word(DataClassJsonMixin):
    word: str
    meaning: str
    created_at: datetime = field(
        metadata=config(encoder=datetime.isoformat, decoder=datetime.fromisoformat)
    )


@dataclass
class WordBookStats:
    total: int
    letter_counts: dict[str, int]
    recent: list[Word]


@dataclass
class WordBook(DataClassJsonMixin):
    words: dict[str, Word] = field(default_factory=dict)

    def add_word(self, word: str, meaning: str) -> bool:
        word = word.strip().lower()
        meaning = meaning.strip()
        if not word:
            raise ValidationError("单词不能为空")
        if not meaning:
            raise ValidationError("释义不能为空")
        if word in self.words:
            return False
        self.words[word] = Word(word, meaning, datetime.now())
        return True

    def delete_word(self, word: str) -> bool:
        return self.words.pop(word.strip().lower(), None) is not None

    def list_words(self, limit: int | None = None) -> list[Word]:
        words = sorted(self.words.values(), key=lambda item: item.word)
        if limit is None:
            return words
        return words[:limit]

    def search(self, keyword: str) -> list[Word]:
        keyword = keyword.strip().lower()
        if not keyword:
            return []
        matches = [
            item
            for item in self.words.values()
            if keyword in item.word.lower() or keyword in item.meaning.lower()
        ]
        return sorted(matches, key=lambda item: item.word)

    def stats(self) -> WordBookStats:
        counts = Counter(item.word[:1] for item in self.words.values() if item.word)
        recent = sorted(
            self.words.values(),
            key=lambda item: item.created_at.timestamp(),
            reverse=True,
        )[:5]
        return WordBookStats(
            total=len(self.words),
            letter_counts=dict(sorted(counts.items())),
            recent=recent,
        )

    def pick_review_words(self, count: int) -> list[Word]:
        return random.sample(list(self.words.values()), k=min(count, len(self.words)))
