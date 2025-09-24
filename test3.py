from functools import reduce
######## 高阶 #######
def fn(x):
  return x*x
l = map(fn, [1, 2, 3])
# print(list(l)) # [1, 4, 9]
# print(list(map(str, [1, 2, 3, 4, 5]))) # ['1', '2', '3', '4', '5']
def fn(x, y):
  return x+y
l = reduce(fn, [1, 2, 3])
# print(l)

def fn(x, y):
  return x *10 + y
l = [1, 3, 5, 7, 9]
m = reduce(fn, l)
# print(m) # 13579

###### str转换为int #######
digits = {'0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9}
def char2num(s):
  return digits[s]

i = reduce(fn, map(char2num, '13579'))
# print(i) # 13579

def str2int(s):
  def fn(x, y):
    return x * 10 + y
  def char2num(s):
    return digits[s]
  return reduce(fn, map(char2num, s))

# print(str2int('13579'))

def normalize(name):
    return name[0].upper() + name[1:].lower()

# 测试:
L1 = ['adam', 'LISA', 'barT']
L2 = list(map(normalize, L1))
# print(L2) # ['Adam', 'Lisa', 'Bart']

#Python提供的sum()函数可以接受一个list并求和，请编写一个求积prod()函数，可以接受一个list并利用reduce()求积：
def prod(L):
    return reduce(lambda x, y: x*y, L)

# print('3 * 5 * 7 * 9 =', prod([3, 5, 7, 9]))
# if prod([3, 5, 7, 9]) == 945:
#     print('测试成功!')
# else:
#     print('测试失败!')

#利用map和reduce编写一个str2float函数，把字符串'123.456'转换成浮点数123.456：
def str2float(s):
    digits = {'0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9}
    def char2num(s):
      return digits[s]
    ls = s.split('.')
    def fn(x, y):
      return x * 10 + y
    n = reduce(fn, map(char2num, ls[0]))
    if len(ls) > 1:
     m = reduce(fn, map(char2num, ls[1])) / 10**len(ls[1])
    else:
      m = 0
    return n + m

def str2float(s):
    digits = {'0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9}
    def char2num(s):
      return digits[s]
    def str2int(s):
      return reduce(lambda x, y: x*10 + y, map(char2num, s))
    if '.' in s:
      int_s, float_s = s.split('.')
      result = str2int(int_s)
      if float_s:
        result += str2int(float_s) / 10**len(float_s)
      return result
    else:
      return str2int(s)

# print('str2float(\'123.456\') =', str2float('123.456'), str2float('123456'))
# if abs(str2float('123.456') - 123.456) < 0.00001:
#     print('测试成功!')
# else:
#     print('测试失败!')

def count():
    def f(j):
        # def g():
        #     return j*j
        return lambda: j * j #g
    fs = []
    for i in range(1, 4):
        fs.append(f(i)) # f(i)立刻被执行，因此i的当前值被传入f()
    return fs

f1, f2, f3 = count()
# print(f1(), f2(), f3())

def createCounter():
    n = 0
    def counter():
      # nonlocal声明该变量不是当前函数的局部变量
        nonlocal n
        n = n + 1
        return n
    return counter

# 测试:
counterA = createCounter()
# print(counterA(), counterA(), counterA(), counterA(), counterA()) # 1 2 3 4 5
# counterB = createCounter()
# if [counterB(), counterB(), counterB(), counterB()] == [1, 2, 3, 4]:
#     print('测试通过!')
# else:
#     print('测试失败!')

def is_odd(n):
    return n % 2 == 1

L = list(filter(lambda n: n%2 == 1, range(1, 20)))
print(L) # [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]

# 判断当前模块是否是直接运行的，如果是通过其他方式调用的，则返回False，比如在编辑器里运行的
def isMain():
  if __name__ == '__main__':
      print('__name__ is __main__')
  else:
      return False
isMain()