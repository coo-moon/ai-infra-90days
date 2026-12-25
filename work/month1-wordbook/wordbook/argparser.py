from __future__ import annotations

import argparse
from pathlib import Path

DEFAULT_DATA_PATH = Path("data/words.json")


def _non_negative_int(value: str) -> int:
    try:
        number = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"需要整数，收到 {value!r}") from exc
    if number < 0:
        raise argparse.ArgumentTypeError("必须是非负整数")
    return number


def _positive_int(value: str) -> int:
    try:
        number = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"需要整数，收到 {value!r}") from exc
    if number <= 0:
        raise argparse.ArgumentTypeError("必须是正整数")
    return number


class WordbookArgParser:
    def __init__(self) -> None:
        self.parser = argparse.ArgumentParser(prog="wordbook", description="命令行单词本")
        self.subparsers = self.parser.add_subparsers(dest="command", required=True)

        self.parser_add = self.subparsers.add_parser("add", help="添加单词和释义；重复单词不覆盖")
        self.parser_list = self.subparsers.add_parser("list", help="按字母序列出，可限制数量")
        self.parser_search = self.subparsers.add_parser("search", help="按单词或释义模糊搜索")
        self.parser_review = self.subparsers.add_parser("review", help="随机抽 N 个单词，进入自测模式")
        self.parser_delete = self.subparsers.add_parser("delete", help="删除单词；不存在时给出提示")
        self.parser_stats = self.subparsers.add_parser("stats", help="显示总数、首字母分布、最近添加的 5 个")
        self.parser_export = self.subparsers.add_parser("export", help="导出为 CSV 或 JSON")

        self.parser.add_argument(
            "--data",
            type=Path,
            default=DEFAULT_DATA_PATH,
            help="数据文件路径（默认 data/words.json）",
        )
        # 子命令后也允许写 --data；default=SUPPRESS 避免覆盖前面已经给出的值。
        for subparser in (
            self.parser_add,
            self.parser_list,
            self.parser_search,
            self.parser_review,
            self.parser_delete,
            self.parser_stats,
            self.parser_export,
        ):
            subparser.add_argument(
                "--data",
                type=Path,
                default=argparse.SUPPRESS,
                help="数据文件路径（也可写在子命令后）",
            )

        self.parser_add.add_argument("word")
        self.parser_add.add_argument("-m", "--meaning", required=True)

        self.parser_list.add_argument("--limit", type=_non_negative_int, default=None, help="最多显示几条")

        self.parser_search.add_argument("word")

        self.parser_review.add_argument("--count", type=_positive_int, required=True, help="抽取几个单词")

        self.parser_delete.add_argument("word")

        self.parser_export.add_argument("--format", required=True, choices=["json", "csv"])
        self.parser_export.add_argument("--out", "--output", dest="output", required=True, help="输出文件路径")

    def parse_args(self, argv: list[str] | None = None) -> argparse.Namespace:
        return self.parser.parse_args(argv)
