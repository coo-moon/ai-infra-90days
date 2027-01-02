from functools import reduce
import logging

def str2num(s):
    return int(s)
"""     if '.' in s:
        return float(s)
    else: """

def calc(exp):
    ss = exp.split('+')
    ns = map(str2num, ss)
    return reduce(lambda acc, x: acc + x, ns)

def main():
    try:
        r = calc('100 + 200 + 345')
        print('100 + 200 + 345 =', r)
        r = calc('99 + 88 + 7.6')
        print('99 + 88 + 7.6 =', r)
    except BaseException as e:
        logging.error(e,'Exception occured')

# main()
from typing import Any
import unittest
class Student(object):
    def __init__(self,name,score):
        self.name = name
        self.score = score
    def getGrade(self):
        if self.score >= 80 and self.score <=100:
            return 'A'
        elif self.score < 80:
            return 'B'
    @property
    def score(self):
        return self._score
    @score.setter
    def score(self,value):
        if value < 0 or value > 100:
            raise ValueError('score cannot only between 0 and 100')
        self._score = value        


class TestStudent(unittest.TestCase):
    def test_init(self):
        s1 = Student('coo',99)
        self.assertEqual(s1.name,'coo')
        self.assertEqual(s1.score,99)
    def test_80_to_100(self):
        s1 = Student('a',80)
        s2 = Student('b',100)
        self.assertEqual(s1.getGrade(),'A')
        self.assertEqual(s2.getGrade(),'A')
    def test_below_80(self):
        s1 = Student('a',79)
        self.assertEqual(s1.getGrade(),'B')
    def test_unlegal_score(self):
        with self.assertRaises(ValueError):
            s = Student('coo',-1)

fpath = '/Users/coo/source/Learning/work/D13/prac.py'
""" with open(fpath,'r') as f:
    str = f.read()
    print(str)

with open(fpath,'w') as f:
    f.write('hello world')
    f.write('hi there') """
import os

print(os.path.abspath('.'))
print(os.path.exists('/Users/coo/source/Learning/work/D13/prac.py'))

for file in os.listdir('.'):
    print(file)


