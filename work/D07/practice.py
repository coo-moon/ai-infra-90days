""" 利用map()函数，把用户输入的不规范的英文名字，
变为首字母大写，其他小写的规范名字。
输入：['adam', 'LISA', 'barT']，输出：['Adam', 'Lisa', 'Bart']： """
def normalize(word: str):
    return word[0].upper() + word[1:].lower()

L1 = ['adam', 'LISA', 'barT']
L2 = list(map(normalize, L1))
print(L2)

""" 总结：字符串都是不可变对象，要想改变字符串需要重新拼接。 """

""" Python提供的sum()函数可以接受一个list并求和，请编写一个prod()函数，可以接受一个list并利用reduce()求积 """

from functools import reduce

def prod(L):
    return reduce(mutiply,L)

def mutiply(x,y):
    return x * y

print('3 * 5 * 7 * 9 =', prod([3, 5, 7, 9]))
if prod([3, 5, 7, 9]) == 945:
    print('测试成功!')
else:
    print('测试失败!')

    """ 利用map和reduce编写一个str2float函数，把字符串'123.456'转换成浮点数123.456： """
from functools import reduce

DICT = {'0':0, '1':1, '2':2, '3':3, '4':4, '5':5, '6':6, '7':7, '8':8, '9':9}
def str2float(s: str):
    dotIndex = s.find('.')
    if dotIndex == -1:
        return reduce(lambda x,y:x*10 + y,map(lambda char:DICT[char],s))
    int_list = map(lambda c:DICT[c],s[:dotIndex])
    dec_list = map(lambda c:DICT[c],s[dotIndex+1:])
    int_float = reduce(lambda x,y: x*10+y,int_list)
    dec_float = reduce(getDec,enumerate(dec_list),0.0)
    return int_float + dec_float

def getDec(res,t: tuple):
    index = t[0] + 1
    value = t[1]
    return res + (value/(10 ** index))

print('str2float(\'123.456\') =', str2float('123.456'))
if abs(str2float('123.456') - 123.456) < 0.00001:
    print('测试成功!')
else:
    print('测试失败!')

""" 总结: Map 函数用于将一个 list 通过传入函数转换为另一个 list
Reduce 函数用于将一个 list 中的元素依次计算得到一个值, 默认值为第一个元素, 也可以自定义 """