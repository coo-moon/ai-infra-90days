""" 
函数参数
1. 默认参数
def func(a,b=10)
func(2)
2. 可变参数
def sum(*args)
sum(1,2,3)
本质是接受一个 list
3. 关键字参数
def func(a,**args)
func(a,x = 1,y =2)
关键字参数本身就是可变参数, 本质是 dict, 所有关键字参数都会被组装进 args
4. 命名关键字参数
def func(a,*,b,c)
func(1,b = 1, c = 2)
命名关键字参数和关键字参数没有关系,他主要目的是让函数定义和和函数调用更清晰, 因为必须要写出变量名且与形参名字相同
"""
""" 组合关键字参数 """
def func(a,b=0,*args,x,y=1,**kw):
    print(f'a:{a},b:{b},args:{args},x={x},y={y},kw={kw}')

func(1,2,3,4,x = 11,g = 12,h=13)


""" 用 filter 求素数,埃氏筛法 """
def odd_iterator():
    n = 1
    while True:
        n += 2
        yield n


def prime_itrator():
    yield 2
    it = odd_iterator()
    while True:
        n = next(it)
        yield n
        prime = filter(lambda x,current_n = n: x%current_n > 0,it)

it = prime_itrator()
for i in range(10):
    print(next(it))

""" 回数是指从左向右读和从右向左读都是一样的数，例如12321，909。请利用filter()筛选出回数： """
def is_palindrome(n):
    l = list()
    while n > 0:
        x = n % 10
        n = n // 10
        l.append(x)
    for i in range(len(l)//2+1):
        if l[i] == l[-i-1]:
            continue
        else:
            return False
    return True


# 测试:
output = filter(is_palindrome, range(1, 1000))
print('1~1000:', list(output))
if list(filter(is_palindrome, range(1, 200))) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 22, 33, 44, 55, 66, 77, 88, 99, 101, 111, 121, 131, 141, 151, 161, 171, 181, 191]:
    print('测试成功!')
else:
    print('测试失败!')
    

print(sorted([5,4,3,2,1],key = None))

""" 请用sorted()对上述列表分别按名字排序： """
L = [('Bob', 75), ('Adam', 92), ('Bart', 66), ('Lisa', 88)]

def by_name(t):
    return t[0]

def by_score(t):
    return t[1]

L2 = sorted(L, key=by_name)
L3 = sorted(L, key=by_score,reverse=True)
print(L2,'\n',L3)


""" 利用闭包返回一个计数器函数，每次调用它返回递增整数：

 """

def createCounter():
    x = 0
    def generateNum():
        nonlocal x
        x += 1
        return x
    return generateNum

# 测试:
counterA = createCounter()
print(counterA(), counterA(), counterA(), counterA(), counterA()) # 1 2 3 4 5
counterB = createCounter()
if [counterB(), counterB(), counterB(), counterB()] == [1, 2, 3, 4]:
    print('测试通过!')
else:
    print('测试失败!')



L = list(filter(lambda x:x%2 != 0, range(1, 20)))
print(L)