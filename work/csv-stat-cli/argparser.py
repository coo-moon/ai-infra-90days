import argparse

def get_args():
    main_parser = argparse.ArgumentParser('csv-stat-cli')
    sub_parser = main_parser.add_subparsers(dest='cmd',required=True)
    p1 = sub_parser.add_parser('summary',help='汇总')
    p2 = sub_parser.add_parser('filter',help='过滤')
    p3 = sub_parser.add_parser('sort',help='排序')
    p4 = sub_parser.add_parser('group',help='分组')
    p1.add_argument('filename')
    p2.add_argument('filename')
    p3.add_argument('filename')
    p4.add_argument('filename')
    p2.add_argument('--where',required=True)
    p3.add_argument('--by',required=True)
    p3.add_argument('--desc',action='store_true')
    p3.add_argument('--top',type=int)
    p4.add_argument('--by',required=True)
    p4.add_argument('--value',required=True)
    p4.add_argument('--op',choices=['count','min','max','mean','sum'],required=True)
    p4.add_argument('--top',type=int,required=True)
    return main_parser.parse_args()
    
