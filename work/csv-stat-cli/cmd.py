from pathlib import Path
import csv
import logging
import statistics as st
from collections import defaultdict
def _is_file_exists(path: Path|str):
    filepath = Path(path)
    if not filepath.exists():
        return False
    else:
        return True
def execute_command(args):
    filepath = args.filename
    if not _is_file_exists(filepath):
        raise FileNotFoundError
    else:
        match args.cmd:
            case 'summary':
                _cmd_summary(filepath)
            case 'filter':
                _filter(filepath,where=args.where)
            case 'sort':
                _sort(filepath,by_col=args.by,desc=args.desc,top=args.top)
            case 'group':
                _group(filepath,by=args.by,value=args.value,op=args.op,top=args.top)

def to_numeric(str:str) -> float|None:
    try:
        return float(str)
    except ValueError as e:
        return None

def load_csv(filepath: Path|str):
    with open(filepath,'r') as csvfile:
        reader = csv.reader(csvfile)
        header = next(reader)
        rows = list(row for row in reader if row)
    return header,rows

def _cmd_summary(filepath: Path|str):
    header,reader = load_csv(filepath)
    col_count = len(header)
    row_count = len(reader)
    map = defaultdict(list) # dict[colname,list[int|str]]
    for row in reader:
        if len(row) == 0:
            continue
        for i in range(len(header)):
            col_name = header[i]
            col_val = row[i]
            if col_val == None:
                continue
            col_number = to_numeric(col_val)
            l = map[col_name]
            if not l:
                map[col_name] = list()

            if col_number == None:
                map[col_name].append(col_val)
            else:
                map[col_name].append(col_number)


    for colname,l in map.items():
        if isinstance(l[0],str):
            uni_str_num = len(set(l))
            print(f'Column {colname} has {uni_str_num} unique value\n')
        else:
            col_min = min(l)
            col_max = max(l)
            col_mean = st.mean(l)
            print(f'Column {colname}: min:{col_min},max:{col_max},mean:{col_mean}\n')

def _sort(filepath: Path|str,*,by_col:str,desc:bool = False,top:int = 3):
    header,reader = load_csv(filepath)
    col_index = header.index(by_col)
    reader.sort(key= lambda x: x[col_index],reverse=desc)
    length = min(top,reader.__len__())
    for i in range(length):
        print(reader[i])

def _filter(filepath: Path|str, *, where: str):
    header,reader = load_csv(filepath)
    col_name,val = where.split('=')
    col_index = header.index(col_name)
    res_list = list(filter(lambda x:x[col_index] == val,reader))
    print(res_list)

def _group(filepath: Path|str, * ,by:str, value: str, op: str,top: int):
    header,reader = load_csv(filepath)
    groups = defaultdict(list)
    by_index = header.index(by)
    value_index = header.index(value)
    for row in reader:
        groups[row[by_index]].append(row)
    values = defaultdict(list)
    for key,rows in groups.items():
        for row in rows:
            num = to_numeric(row[value_index])
            if num is not None:
                values[key].append(num)
    count = 0
    for key,vals in values.items():
        match op:
            case 'min':
                print(f'Group {key}: min {min(vals)}')
            case 'max':
                print(f'Group {key}: max {max(vals)}')
            case 'mean':
                print(f'Group {key}: mean {st.mean(vals)}')
            case 'count':
                print(f'Group {key}: count {len(vals)}')
            case 'sum':
                print(f'Group {key}: sum: {sum(vals)}')
        count += 1
        if count == top:
            break
         




            






            