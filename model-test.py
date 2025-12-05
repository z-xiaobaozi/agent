######## 各种工具组件的使用练习 #######
from collections import defaultdict
"""
Python中通过Key访问字典，当Key不存在时，会引发‘KeyError’异常。
为了避免这种情况的发生，可以使用collections类中的defaultdict()方法来为字典提供默认值
defaultdict是内置数据类型dict的一个子类，基本功能与dict一样，只是重写了一个方法missing(key)和增加了一个可写的对象变量default_factory

"""
s = [('yellow', 1), ('blue', 2), ('yellow', 3), ('blue', 4), ('red', 1)]
d = defaultdict(list)
for key, v in s:
  d[key].append(v)

a = d.items()
print(a) # dict_items([('yellow', [1, 3]), ('blue', [2, 4]), ('red', [1])])
b = sorted(a)
print(b) # [('blue', [2, 4]), ('red', [1]), ('yellow', [1, 3])]
print(type(a), type(b), len(a), len(b)) # <class 'dict_items'> <class 'list'>

######### 设置default_factory为int，使得defaultdict可以用于计数
s = "csjaksjaaccas"
i = defaultdict(int)
for k in s:
  i[k] += 1

print(i) # defaultdict(<class 'int'>, {'c': 3, 's': 3, 'j': 2, 'a': 4, 'k': 1})
print(sorted(i.items())) # [('a', 4), ('c', 3), ('j', 2), ('k', 1), ('s', 3)]