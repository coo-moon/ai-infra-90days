""" height = float(input('tap your height in inches: '))
weight = float(input('tap your weight in pounds: '))
bmi = weight / (height ** 2) """
""" if bmi < 18.5:
    print('your bmi is', bmi, 'which means you are underweight' )
elif bmi >=18.5 and bmi <25:
    print('your bmi is', bmi, 'which means you are normal weight' )
elif bmi >=25 and bmi < 28:
    print('your bmi is', bmi, 'which means you are overweight' )
elif bmi > 28:
    print('your bmi is', bmi, 'which means you are obese' )
else:
    print('your bmi is', bmi, 'which means you are morbidly obese' ) """
""" match bmi:
    case bmi if bmi < 18.5:
        print('your bmi is', bmi, 'which means you are underweight' )
    case 18.5:
        print('your bmi is', bmi, 'which means you are normal weight' )
    case bmi if bmi >= 25 and bmi < 28:
        print('your bmi is', bmi, 'which means you are overweight' )
    case _:
        print('your bmi is', bmi, 'which means you are obese' ) """
""" names = ['ali', 'ahmad', 'sara', 'mohammad', 'fatima']
for name in names:
    print(name) """
""" res = 0
for i in range(101):
    res = res +i
print(res) """
""" n = 99
res = 0
while n > 0:
    res = res + n
    n= n - 2
print(res) """
""" import math
def quadratic(a,b,c):
    return (-b+math.sqrt(b*b - 4*a*c)) / (2*a),(-b-math.sqrt(b*b - 4*a*c)) / (2*a)
print(quadratic(1,3,-4)) """
""" def hanoi(n,a,b,c):
    if n == 1:
        print(f"{a} -> {c}")
        return
    hanoi(n-1,a,c,b)
    print(f"{a} -> {c}")
    hanoi(n-1,b,a,c)
hanoi(4,'a','b','c') """

""" def trim(s):
    head = 0
    tail = len(s) -1
    if head >= tail:
        return s
    while head < len(s):
        if s[head] != ' ':
            break
        head += 1

    while tail >=0:
        if s[tail] != ' ':
            break
        tail -= 1
    return s[head:tail+1]

# 测试:
if trim('hello  ') != 'hello':
    print('测试失败!')
elif trim('  hello') != 'hello':
    print('测试失败!')
elif trim('  hello  ') != 'hello':
    print('测试失败!')
elif trim('  hello  world  ') != 'hello  world':
    print('测试失败!')
elif trim('') != '':
    print('测试失败!')
elif trim('    ') != '':
    print('测试失败!')
else:
    print('测试成功!') """

""" def findMinAndMax(list):
    if len(list) == 0:
        return (None,None)
    min = list[0]
    max = list[0]
    for elem in list:
        if elem < min:
            min = elem
        elif elem > max:
            max = elem
    return (min,max)

# 测试
if findMinAndMax([]) != (None, None):
    print('测试失败!')
elif findMinAndMax([7]) != (7, 7):
    print('测试失败!')
elif findMinAndMax([7, 1]) != (1, 7):
    print('测试失败!')
elif findMinAndMax([7, 1, 3, 9, 5]) != (1, 9):
    print('测试失败!')
else:
    print('测试成功!') """

L1 = ['Hello', 'World', 18, 'Apple', None]
L2 = [x.lower() for x in L1 if isinstance(x,str)]
print(L2)
if L2 == ['hello', 'world', 'apple']:
    print('测试通过!')
else:
    print('测试失败!')