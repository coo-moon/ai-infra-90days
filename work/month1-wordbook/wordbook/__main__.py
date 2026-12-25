from __future__ import annotations

import argparse
import sys
from collections.abc import Callable
from pathlib import Path

from .argparser import WordbookArgParser
from .models import ExportFormat, ValidationError
from .storage import (
    DataError,
    data_lock,
    export_csv,
    export_json,
    load_wordbook,
    save_wordbook,
)


def _cmd_add(args: argparse.Namespace) -> int:
    path: Path = args.data
    with data_lock(path):
        book = load_wordbook(path)
        if not book.add_word(args.word, args.meaning):
            print(f"单词已存在：{args.word.strip().lower()}", file=sys.stderr)
            return 1
        save_wordbook(path, book)
    print(f"已添加：{args.word.strip().lower()}")
    return 0


def _cmd_list(args: argparse.Namespace) -> int:
    book = load_wordbook(args.data)
    words = book.list_words(args.limit)
    if not words:
        print("暂无单词")
        return 0
    for word in words:
        print(f"{word.word}: {word.meaning}")
    return 0


def _cmd_search(args: argparse.Namespace) -> int:
    keyword = args.word.strip()
    if not keyword:
        print("错误：搜索关键词不能为空", file=sys.stderr)
        return 2
    matches = load_wordbook(args.data).search(keyword)
    if not matches:
        print("未找到匹配的单词")
        return 1
    for word in matches:
        print(f"{word.word}: {word.meaning}")
    return 0


def _cmd_review(args: argparse.Namespace) -> int:
    book = load_wordbook(args.data)
    if not book.words:
        print("词库是空的，无法开始自测")
        return 1
    words = book.pick_review_words(args.count)
    correct = 0
    wrong: list[str] = []
    for word in words:
        try:
            answer = input(f"{word.word} 的释义是：").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return 1
        if answer.casefold() == word.meaning.casefold():
            print("答对了")
            correct += 1
        else:
            print(f"答错了，正确答案：{word.meaning}")
            wrong.append(word.word)
    print(f"本次共 {len(words)} 题，答对 {correct} 题")
    if wrong:
        print("错题：" + ", ".join(wrong))
    return 0


def _cmd_delete(args: argparse.Namespace) -> int:
    path: Path = args.data
    with data_lock(path):
        book = load_wordbook(path)
        if not book.delete_word(args.word):
            print(f"单词不存在：{args.word.strip().lower()}", file=sys.stderr)
            return 1
        save_wordbook(path, book)
    print(f"已删除：{args.word.strip().lower()}")
    return 0


def _cmd_stats(args: argparse.Namespace) -> int:
    book = load_wordbook(args.data)
    stats = book.stats()
    if stats.total == 0:
        print("暂无单词")
        return 0
    print(f"总数：{stats.total}")
    print("首字母分布：")
    for letter, count in stats.letter_counts.items():
        print(f"  {letter}: {count}")
    print("最近添加的 5 个：")
    for word in stats.recent:
        print(f"  {word.word}: {word.meaning}")
    return 0


def _cmd_export(args: argparse.Namespace) -> int:
    book = load_wordbook(args.data)
    output = Path(args.output)
    if ExportFormat(args.format) is ExportFormat.CSV:
        export_csv(output, book.words)
    else:
        export_json(output, book.words)
    print(f"已导出 {len(book.words)} 个单词到 {output}")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = WordbookArgParser().parse_args(argv)
    handlers: dict[str, Callable[[argparse.Namespace], int]] = {
        "add": _cmd_add,
        "list": _cmd_list,
        "search": _cmd_search,
        "review": _cmd_review,
        "delete": _cmd_delete,
        "stats": _cmd_stats,
        "export": _cmd_export,
    }
    try:
        return handlers[args.command](args)
    except ValidationError as exc:
        print(f"错误：{exc}", file=sys.stderr)
        return 2
    except DataError as exc:
        print(f"错误：{exc}", file=sys.stderr)
        return 2
    except PermissionError as exc:
        print(f"错误：没有访问数据文件的权限：{exc}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"错误：读写数据文件失败：{exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
