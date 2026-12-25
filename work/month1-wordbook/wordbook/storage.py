from __future__ import annotations

import csv
import json
import os
import tempfile
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

try:
    import fcntl
except ImportError:  # pragma: no cover - Windows 等平台没有 fcntl
    fcntl = None  # type: ignore[assignment]

from datetime import datetime

from .models import Word, WordBook

SCHEMA_VERSION = 1


class DataError(Exception):
    """数据文件损坏或结构不合法。"""


def _to_payload(words: dict[str, Word]) -> dict[str, object]:
    ordered = sorted(words.values(), key=lambda item: item.word)
    return {
        "version": SCHEMA_VERSION,
        "words": [item.to_dict() for item in ordered],
    }


def load_wordbook(path: str | Path) -> WordBook:
    """读取数据文件；文件不存在时自动创建空结构。"""
    path = Path(path)
    if not path.exists():
        book = WordBook()
        save_wordbook(path, book)
        return book

    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise DataError(f"数据文件不是有效的 UTF-8 文本: {exc}") from exc
    try:
        payload = json.loads(text)
    except json.JSONDecodeError as exc:
        raise DataError(f"数据文件 JSON 解析失败: {exc}") from exc

    if not isinstance(payload, dict):
        raise DataError("数据文件顶层必须是 JSON 对象")
    if payload.get("version") != SCHEMA_VERSION:
        raise DataError(f"不支持的数据版本: {payload.get('version')!r}")
    records = payload.get("words")
    if not isinstance(records, list):
        raise DataError("数据文件缺少 words 数组")

    words: dict[str, Word] = {}
    for index, record in enumerate(records, start=1):
        try:
            if not isinstance(record, dict):
                raise ValueError("每条单词数据必须是 JSON 对象")
            word = Word.from_dict(record)
            if not (
                isinstance(word.word, str)
                and isinstance(word.meaning, str)
                and isinstance(word.created_at, datetime)
            ):
                raise ValueError("word、meaning、created_at 类型不正确")
            word.word = word.word.strip().lower()
            if not word.word:
                raise ValueError("word 不能为空")
        except (ValueError, TypeError, KeyError, AttributeError) as exc:
            raise DataError(f"第 {index} 条单词数据无效: {exc}") from exc
        if word.word in words:
            raise DataError(f"第 {index} 条单词数据重复: {word.word}")
        words[word.word] = word
    return WordBook(words)


def save_wordbook(path: str | Path, book: WordBook) -> None:
    """原子写入：先写同目录临时文件，再 os.replace 替换原文件。"""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        dir=path.parent,
        prefix=f".{path.name}.",
        suffix=".tmp",
    )
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as file:
            json.dump(_to_payload(book.words), file, ensure_ascii=False, indent=2)
            file.write("\n")
            file.flush()
            os.fsync(file.fileno())
        os.replace(tmp_path, path)
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise


@contextmanager
def data_lock(path: str | Path) -> Iterator[None]:
    """给读-改-写操作加进程间文件锁（有 fcntl 的平台）。"""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    lock_path = path.with_name(path.name + ".lock")
    with lock_path.open("a+", encoding="utf-8") as lock_file:
        if fcntl is not None:
            fcntl.flock(lock_file.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            if fcntl is not None:
                fcntl.flock(lock_file.fileno(), fcntl.LOCK_UN)


def export_csv(path: str | Path, words: dict[str, Word]) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["word", "meaning", "created_at"]
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for word in sorted(words.values(), key=lambda item: item.word):
            writer.writerow(word.to_dict())


def export_json(path: str | Path, words: dict[str, Word]) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(_to_payload(words), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
