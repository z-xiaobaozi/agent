import json
########### class ######
class Student (object):
  def __init__(self, name, age):
    self.name = name
    self.age = age
    self.__initname = name # __initname 是一个private变量，实例取值是取不到这个参数的，只有内部方法可以

  def print_age(self):
    print('%s: %s' % (self.name, self.age))

  def get_initname (self):
    print(f"init_name: {self.__initname}")
  def set_initname (self, name):
    self.__initname = name

bart = Student('Bart Simpson', 18)
lisa = Student('Lisa Simpson', 20)
# print(f'name: {bart.name}, init_name: {bart.__initname}') # bart.__initname 取不到的
# bart.get_initname() # bart.__initname 是可以取到的
# bart.set_initname('Bary')
# bart.get_initname()
# bart.print_age()
# lisa.print_age()
# bart.name = 'Baby'
# bart.print_age()

# 把下面的Student对象的gender字段对外隐藏起来，用get_gender()和set_gender()代替，并检查参数有效性
class Student(object):
    def __init__(self, name, gender):
        self.name = name
        self.__gender = gender
    def get_gender(self):
       return self.__gender
    def set_gender(self, gender):
       self.__gender = gender

# 测试:
bart = Student('Bart', 'male')
if bart.get_gender() != 'male':
    print('测试失败!')
else:
    bart.set_gender('female')
    if bart.get_gender() != 'female':
        print('测试失败!')
    else:
        print('测试成功!')


class Animal(object):
   def run(self):
      print('Animal running......')

class Cat(Animal):
    pass

class Dog(Animal):
    def run(self):
       print('Dog running........')

class Car(object):
    def run(self):
       print('Car running.........')

class Stone(object):
   pass

def run_twice(animal):
   animal.run()
   animal.run()

# run_twice(Animal())
# run_twice(Cat())
# run_twice(Dog())
# run_twice(Car())
# run_twice(Stone()) # 'Stone' object has no attribute 'run'

a = list()
b = Animal()
c = Dog()
# print(isinstance(a, list))
# print(isinstance(b, Animal))
# print(isinstance(c, Dog))
# print(isinstance(c, Animal))

# print(type(123)) # <class 'int'>
# print(type('123')) # <class 'str'>
# print(type(None)) # <class 'NoneType'>
# print(type(b)) # <class '__main__.Animal'>
# print(type(c)) # <class '__main__.Dog'>
# print(type({"name": "Bary"})) # <class 'dict'>
# print(type(123) == int)
# print(type('123') == str)
# print(type('abc')== type('123'))

# print(isinstance([123, 12], (list, tuple))) # true

class My_object(object):
    def __init__(self):
       self.x = 10
    def power(self):
       return self.x * self.x

obj = My_object()
# print(hasattr(obj, 'x')) # True
# print(hasattr(obj, 'y')) # False
# setattr(obj, 'y', 9)
# print(getattr(obj, 'y')) # 9
# print(obj.y) # 9
# print(getattr(obj, 'z', '404')) # 404
# print(hasattr(obj, 'power'))
# p = getattr(obj, 'power')
# print(p()) # 100

class Student(object):
    count = 0

    def __init__(self, name):
        self.name = name
        # Student.count += 1
        self.__class__.count += 1

# 测试:
if Student.count != 0:
    print('测试失败!', Student.count)
else:
    bart = Student('Bart')
    if Student.count != 1:
        print('测试失败!', Student.count)
    else:
        lisa = Student('Bart')
        if Student.count != 2:
            print('测试失败!', Student.count)
        else:
            print('Students:', Student.count)
            print('测试通过!')

# 请利用@property给一个Screen对象加上width和height属性，以及一个只读属性resolution (width * height) 
class Screen(object):
    @property
    def width (self):
       return self._width
    @width.setter
    def width(self, value):
      self._width = value
    
    @property
    def height (self):
       return self._height
    @height.setter
    def height(self, value):
       self._height = value
    @property
    def resolution (self):
       return self.width * self.height

# 测试:
s = Screen()
s.width = 1024
s.height = 768
# print('resolution =', s.resolution)
# if s.resolution == 786432:
#     print('测试通过!')
# else:
#     print('测试失败!')

############ 枚举 ##########
from enum import Enum,unique
@unique
class Gender(Enum):
   Male = 0
   Female = 1
class Student(object):
   def __init__(self, name, gender):
      self.name = name
      if isinstance(gender, Gender):
          self.gender = gender
      elif isinstance(gender, str):
          self.gender = Gender[gender]
      elif isinstance(gender, int):
          self.gender = Gender(gender)
      else:
          raise ValueError('Invalid gender')
# 测试:
bart = Student('Bart', 0)
bart = Student('Bart', Gender.Male)
bart = Student('Bart', 'Male')
if bart.gender == Gender.Male:
    print('测试通过!')
else:
    print('测试失败!')


############ 错误处理 ###########
import logging # 记录日志
def foo(s):
   return 10/int(s)

def bar(s):
   return foo(s) *2

def main():
    try:
      bar(0)
    except Exception as e:
      logging.exception(e)

    finally:
       print('END')

# main()

# 自定义错误
class FooError(ValueError):
   pass

def foo(s):
   n = int(s)
   if n == 0:
      # raise FooError('参数错误，%s' % s)
      raise ValueError('内置的错误类型')
   return 10 /n

# foo(0)
from functools import reduce

def str2num(s):
    return int(s)
    # return float(s)

def calc(exp):
    ss = exp.split('+')
    ns = map(str2num, ss)
    return reduce(lambda acc, x: acc + x, ns)

def main():
    try:
       
      r = calc('100 + 200 + 345')
      print('100 + 200 + 345 =', r)
      r = calc('99 + 88 + 7.6') # int('7.6') 错的
      print('99 + 88 + 7.6 =', r)
    except Exception as e:
       logging.exception(e)
    finally:
       print('END-----')
main()