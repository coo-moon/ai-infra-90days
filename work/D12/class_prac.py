class Student():
    count = 0
    def __init__(self,name):
        self.name = name
        Student.count += 1

# 测试:
if Student.count != 0:
    print('测试失败!')
else:
    bart = Student('Bart')
    if Student.count != 1:
        print('测试失败!')
    else:
        lisa = Student('Bart')
        if Student.count != 2:
            print('测试失败!')
        else:
            print('Students:', Student.count)
            print('测试通过!')
        
class Screen():
    @property
    def weight(self):
        return self._weight
    @weight.setter
    def weight(self,value):
        self._weight = value
    @property
    def height(self):
        return self._height
    @height.setter
    def height(self,value):
        self._height = value
    @property
    def resolution(self):
        return self.height * self.weight
# 测试:
s = Screen()
s.weight = 1024
s.height = 768
print('resolution =', s.resolution)
if s.resolution == 786432:
    print('测试通过!')
else:
    print('测试失败!')


class Chain():
    def __init__(self,path=''):
        self._path = path
    def __getattr__(self, name):
        return Chain(self._path + '/' + name)
    def __call__(self,*args):
        new_path = self._path
        for arg in args:
            new_path = new_path + '/' + arg
        return Chain(new_path)
        
    def __str__(self) -> str:
        return self._path
print(Chain().status.User('coo').timeline.list)

from enum import Enum

Month = Enum('Month', ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'))

for name, member in Month.__members__.items():
    print(name, '=>', member, ',', member.value)






from enum import Enum, unique

class gender(Enum):
    Male = 1
    Female = 2

class Student():
    def __init__(self,name,gender):
        self.name = name
        self.gender = gender

stu1 = Student('coo',gender.Male)
if stu1.gender.value == 1:
    print('pass')

