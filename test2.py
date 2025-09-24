# -*- coding: utf-8 -*-
from collections.abc import Iterable
import math
def my_abs(x):
    if not isinstance(x, (int, float)): # 判断x的类型是否是数字
      raise TypeError('bad type')
    if (x > 0):
        return x
    else:
        return -x
    
# 一个占位的函数，先放着来保证可以继续运行；
def pass_test():
    pass

# a = my_abs(-100)
# print(a)

####### 可以返回多个值 #########
def move(x, y, step, angle=0):
    nx = x + step * math.cos(angle)
    ny = y - step * math.sin(angle)
    return nx, ny

# x, y = move(100, 100, 60, math.pi/6)
# print(x, y)
# r = move(100, 100, 60, math.pi/6)
# print(r) # (151.96152422706632, 70.0) # 返回一个tuple

def enroll (name, gender, age = 6, city = 'Beijing'): # 默认参数必须指向不变对象！str
    print('name:', name)
    print('gender:', gender)
    print('age:', age)
    print('city:', city)

# enroll('Bob', 'male')
# enroll('Bob', 'male', city='Shanghai')
# 若默认参数设置成列表或字典，则每次调用时，会创建一个新的列表或字典，而不是引用同一个对象
def add_end(L = []):
    L.append('END')
    return L
e1 = add_end([1, 2, 3])
# print(e1)
e2 = add_end()
e3 = add_end()
# print(e2, e3) # ['END', 'END'] ['END', 'END']
# 要修改上面的例子，我们可以用None这个不变对象来实现：
def add_end1(L = None):
    if L is None:
        L = []
    L.append('END')
    return L
e2 = add_end1()
e3 = add_end1()
# print(e2, e3) # ['END'] ['END']

def calc(numbers):
    sum = 0
    for n in numbers:
        sum = sum + n * n
    return sum
numbers = [1, 2, 5]
r = calc(numbers)
# print(r) # 30
numbers = [1, 3, 5, 6]
# print(calc(numbers)) # 71
numbers1 = (1, 3, 5, 6) # tuple
ns = calc(numbers1)
print(ns) # 71
################ *numbers 可变参数，调用该函数时，可以传入任意个参数，包括0个参数，这些可变参数在函数调用时自动组装为一个tuple ###############
def calc1(*numbers):
    sum = 0
    for n in numbers:
        sum = sum + n * n
    return sum
# print(calc1(1, 2, 5)) # 30
numbers = [1, 3, 5, 6]
ns = calc1(*numbers)
# print(ns) # 71
################# **other 关键字参数，允许你传入0个或任意个含参数名的参数，这些关键字参数在函数内部自动组装为一个dict ################
def person(name, age, **other): # **other 会生成一个dict
    print(name, age, other)
# person('Bob', 35) # Bob 35 {}
# person(age=35, name='Bob') # Bob 35 {}
# person(name='Bob', age=35, city='Beijing', country='China') # Bob 35 {'city': 'Beijing', 'country': 'China'}
################ 命名关键字参数需要一个特殊分隔符*，*后面的参数被视为命名关键字参数。##########
def person(name, age, *, city = 'Beijing', country): #
    print(name, age, city, country)
# person('Jack', 24, country='China') # Jack 24 Beijing China

########### 参数定义的顺序必须是：必选参数、默认参数、可变参数、命名关键字参数和关键字参数。 ########
def person(name, age, country, *args, **kwargs): 
    print(name, age, 'args=', args, country, kwargs)
# person('Jack', 24, 'male', country='China', city='Beijing') # Jack 24 ('male',) China {'city': 'Beijing'}
# person('Jack', 24, city='Beijing', country='China') # Jack 24 () China {'city': 'Beijing'}
# person('Jack', 24,'China', 'Beijing', 'bc') # Jack 24 ('Beijing', 'bc') 'China' {}
# person('Jack', 24,'China', 'Beijing', x='bc') # Jack 24 ('Beijing',) 'China' {x: 'bc'}
def f2(a, b, c=0, *, d, **kw):
    print('a =', a, 'b =', b, 'c =', c, 'd =', d, 'kw =', kw)
# f2(1, 2, d=3, e=4) # a = 1 b = 2 c = 0 d = 3 kw = {'e': 4}

def mul(*nums):
    # if len(nums) == 0:
    if not nums:
        raise TypeError('参数不能为空')
    sum = 1
    for n in nums:
        sum = sum * n
    return sum
# print('mul(5) =', mul(5))
# print('mul(5, 6) =', mul(5, 6))
# print('mul(5, 6, 7) =', mul(5, 6, 7))
# print('mul(5, 6, 7, 9) =', mul(5, 6, 7, 9))
# if mul(5) != 5:
#     print('mul(5)测试失败!')
# elif mul(5, 6) != 30:
#     print('mul(5, 6)测试失败!')
# elif mul(5, 6, 7) != 210:
#     print('mul(5, 6, 7)测试失败!')
# elif mul(5, 6, 7, 9) != 1890:
#     print('mul(5, 6, 7, 9)测试失败!')
# else:
#     try:
#         mul()
#         print('mul()测试失败!')
#     except TypeError:
#         print('测试成功!')

######## slice ########
# L = ['Michael', 'Sarah', 'Tracy', 'Bob', 'Jack']
# print(L[0:3], L[:3]) # ['Michael', 'Sarah', 'Tracy'] ['Michael', 'Sarah', 'Tracy']
# print(L[-1:], L[-2:-1]) # ['Jack'] ['Bob'] # -1 表示最后一个元素
# L = list(range(100))
# print(L[:5], L[-5:], L[-5:-3]) # [0, 1, 2, 3, 4] [95, 96, 97, 98, 99] [95, 96]
# print(L[:10:2]) # [0, 2, 4, 6, 8] # 前10个数每两个取一个
# print(L[::5]) # [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95] #m步长为5
# print(L[:]) # 复制了一个列表
# print(L[::-1]) # 这是一个倒序的切片
# print('ABCDEF'[::2]) # 'ACE'

# 利用切片操作，实现一个trim()函数，去除字符串首尾的空格
# 双针法
def trim(s):
    if s == '':
        return ''
    head = 0
    end = len(s) -1
    while head <= end and s[head] == ' ':
        head += 1
    while head <= end and s[end] == ' ':
        end -= 1
    return s[head:end+1]
#递归法
def trim(s):
    if not s:
        return ''
    if s[0] == ' ':
        return trim(s[1:])
    if s[-1] == ' ':
        return trim(s[:-1])
    return s
# if trim('hello  ') != 'hello':
#     print('测试失败!')
# elif trim('  hello') != 'hello':
#     print('测试失败!')
# elif trim('  hello  ') != 'hello':
#     print('测试失败!')
# elif trim('  hello  world  ') != 'hello  world':
#     print('测试失败!')
# elif trim('') != '':
#     print('测试失败!')
# elif trim('    ') != '':
#     print('测试失败!')
# else:
#     print('测试成功!')

def findMinAndMax(L):
    if not isinstance(L, Iterable):
      raise TypeError('类型错误，需要iterable')
    if len(L) == 0:
      return (None, None)
    minN = L[0]
    maxL = L[0]
    for x in L:
        if x < minN:
            minN = x
        elif x > maxL:
            maxL = x
    print(minN, maxL)
    return (minN, maxL)

# if findMinAndMax([]) != (None, None):
#     print('测试失败!')
# elif findMinAndMax([7]) != (7, 7):
#     print('测试失败!')
# elif findMinAndMax([7, 1]) != (1, 7):
#     print('测试失败!')
# elif findMinAndMax([7, 1, 3, 9, 5]) != (1, 9):
#     print('测试失败!')
# else:
#     try:
#         findMinAndMax(123)
#         print('测试失败!')
#     except TypeError:
#       print('测试成功!')

########### 列表生成 ###########
L = list(range(1, 10))
# print(L) # [1, 2, 3, 4, 5, 6, 7, 8, 9]
def f():
    L = []
    for i in range(1, 10):
        L.append(i * i)
    return L
L = f()
# print(L) # [1, 4, 9, 16, 25, 36, 49, 64, 81]
def f():
    return [i * i for i in range(1, 10)]
# print(f()) # [1, 4, 9, 16, 25, 36, 49, 64, 81]
def f():
    return [i * i for i in range(1, 10) if i % 2 == 0] # 筛选出仅偶数的平方
# print(f()) # [4, 16, 36, 64]
def f():
    return [m + n for m in "ABC" for n in "XY"] # 双层循环
# print(f()) # ['AX', 'AY', 'BX', 'BY', 'CX', 'CY']

# 列出当前目录下的所有文件和目录名
import os
def f():
    return [name for name in os.listdir('.')]
# print(f()) # ['test2.py', 'volcengine_provider.py', '__pycache__', ...]

d = {'x': 'A', 'y': 'B', 'z': 'C' }
f = [k + '=' + v for k,v in d.items()]
# print(f) #['x=A', 'y=B', 'z=C']

L = ['Hello', 'World', 'IBM', 'Apple']
f = [s.lower() for s in L]
# print(f) # ['hello', 'world', 'ibm', 'apple']

L1 = ['Hello', 'World', 18, 'Apple', None]
L2 = [s.lower() for s in L1 if isinstance(s, str)]
# if L2 == ['hello', 'world', 'apple']:
#     print('测试通过!')
# else:
#     print('测试失败!')

######## 菲波拉契数列 1, 1, 2, 3, 5, 8, 13, 21, 34, ...#####
def fib(max):
    n, a, b = 0, 0, 1
    while n < max:
        print(b)
        a, b = b, a+b
        n += 1
    return 'done'
# print(fib(6)) # 1, 1, 2, 3, 5, 8 done # 输出前6个数

############### generator函数, 遇到yield就返回，再次执行next()时从上次返回的yield点继续执行 #####
def odd():
    print('step 1')
    yield(1)
    print('step 2')
    yield(3)
    print('step 3')
    yield(5)
o = odd()
# print(o) # <generator object odd at 0x76bf5b2d8c40>
# print(next(o)) # step 1
# print(next(o)) # step 2
# print(next(o)) # step 3
# print(next(o)) # Traceback (most recent call last):

##### 杨辉三角 #####
def triangles():
    L = [1]
    yield L
    while True:
        L = [1] + [L[i]+ L[i+1] for i in range(len(L) - 1)] + [1]
        yield L

# 期待输出:
# [1]
# [1, 1]
# [1, 2, 1]
# [1, 3, 3, 1]
# [1, 4, 6, 4, 1]
# [1, 5, 10, 10, 5, 1]
# [1, 6, 15, 20, 15, 6, 1]
# [1, 7, 21, 35, 35, 21, 7, 1]
# [1, 8, 28, 56, 70, 56, 28, 8, 1]
# [1, 9, 36, 84, 126, 126, 84, 36, 9, 1]
n = 0
results = []
for t in triangles():
    results.append(t)
    n = n + 1
    if n == 10:
        break

for t in results:
    print(t)

if results == [
    [1],
    [1, 1],
    [1, 2, 1],
    [1, 3, 3, 1],
    [1, 4, 6, 4, 1],
    [1, 5, 10, 10, 5, 1],
    [1, 6, 15, 20, 15, 6, 1],
    [1, 7, 21, 35, 35, 21, 7, 1],
    [1, 8, 28, 56, 70, 56, 28, 8, 1],
    [1, 9, 36, 84, 126, 126, 84, 36, 9, 1]
]:
    print('测试通过!')
else:
    print('测试失败!')


a = range(3)
for i in a:
#   print(i) # 0 1 2

print([1]+[2]+[1])
 # [1, 2, 1]