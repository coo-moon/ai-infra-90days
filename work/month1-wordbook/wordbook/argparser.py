import argparse

class WordbookArgParser(object):
    def __init__(self):
        self.parser = argparse.ArgumentParser('WordBook',description='First python project')
        self.subparsers = self.parser.add_subparsers(dest='command',required=True)
        self.parser_add = self.subparsers.add_parser('add',help='添加单词和释义；重复单词不覆盖，提示已存在')
        self.parser_list = self.subparsers.add_parser('list',help='按字母序列出，可限制数量')
        self.parser_search = self.subparsers.add_parser('search',help='按单词或释义模糊搜索')
        self.parser_review = self.subparsers.add_parser('review',help ='随机抽 N 个单词，进入自测模式')
        self.parser_delete = self.subparsers.add_parser('delete',help='删除单词；不存在时给出提示')
        self.parser_stats = self.subparsers.add_parser('stats',help = '显示总数、首字母分布、最近添加的 5 个')
        self.parser_export = self.subparsers.add_parser('export',help='导出为 CSV 或 JSON')

        self.parser.add_argument('--data',help='指定数据目录')
        """ add """
        self.parser_add.add_argument('word')
        self.parser_add.add_argument('-m','--meaning',required=True)
        """ list """
        self.parser_list.add_argument('--limit',type=int,help='number listed')
        """ search """
        self.parser_search.add_argument('word')
        """ review """
        self.parser_review.add_argument('--count',type=int,required=True)
        """ delete """
        self.parser_delete.add_argument('word')
        """ stats """
        """ export """
        self.parser_export.add_argument('--format',required=True,choices=['json','csv'])
        self.parser_export.add_argument('--output')
    def parse_args(self):
        return self.parser.parse_args()



