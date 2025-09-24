# -*- coding: utf-8 -*-
########### 以上当Python解释器读取源代码时，为了让它按UTF-8编码读取
#print(100+200+300)
########## 输入
#name = input()
#print(name)
#print(300*1260)
# print('I\'m "Ok"')
# print('I\'m \"Ok\"')
#上面两个是一样的
# print('''item1
# item2
# item3 \nitem4''')
# print(r'''line1
#     line2
#     line3, \n line4''')
# PI = 3.1415926
# print(PI)
# print(10/3) #3.3333333333333335
# print(10//3) #3
# a = 100
# if a >= 10:
#     print("a>10")
# else:
#     print("a<=10")

# print('ABC'.encode('ascii')) # b'ABC' 以字节为单位的bytes,每个字符都只占用一个字节
# print('中文'.encode('utf-8')) # b'\xe4\xb8\xad\xe6\x96\x87'
# print(b'ABC'.decode('ascii')) # 'ABC'
# print(len('ABC')) # 3
# print(len(b'ABC')) # 3
# print(len('中文'.encode('utf-8'))) # 6

########### %运算符就是用来格式化字符串的。在字符串内部，%s表示用字符串替换，%d表示用整数替换，%f表示浮点数。不确定就都用 %s
# print('hello, %s' % 'world!') # hello, world!
# print('hello %s, you have $%d' % ('Mary', 1000)) # hello Mary, you have 1000
# print('rate is %s%%' % 90) # rate is 90% # 用 %%表示%
# print('%.2f' % 3.1415926) # 3.14 # %.2f表示浮点数，%.2f表示保留两位小数
# s1 = 72
# s2 = 85
# r = (s2 - s1) / s1 * 100
# print('提升了%.1f%%' % r) # 提升了18.1% # %.1f表示浮点数，%.1f表示保留一位小数
# print('%2d-%02d' % (3, 1)) # 03-01 # %d表示整数，%02d表示整数，前面补0，总长度为2

# print('hello %s, 你今年成绩提升了 %.1f%%' % ('Mary', 16.168)) # hello Mary, 今年成绩提升了 16.2%
# print('hello {0}, 你今年成绩提升了 {1:.1f}%'.format('Mary', 16.789)) # hello Mary, 今年成绩提升了 16.8%

# list1 = [1, 2, 3, 4, 5]
# print(len(list1), list1[-1], list1[-2]) # 5 5 4
# list1.append(6)
# print(list1) # [1, 2, 3, 4, 5, 6]
# list1.insert(0, 8) # 插入一个元素8在下标0的位置
# print(list1) # [8, 1, 2, 3, 4, 5]
# list1.pop()
# print(list1) # [8, 1, 2, 3, 4]
# list1.pop(1) # 弹出下标为1的元素
# print(list1) # [8, 2, 3, 4]

# s = ['a', 'b']
# b = [1, 'd', s, 3]
# print(s[1], b[2][1]) # b b

########### 元组tuple 不可修改的，但如果其中元素指向的是数组，那么是可以修改list里的内容
# t = (1, 2, 3, 4, 5)
# print(t, t[0], t[-1]) # (1, 2, 3, 4, 5) 1 5
# t1 = (1) # 这代表一个整数，括号可以省略
# t2 = (1,) # 这才是一个元组
# print(t1, t2) # 1 (1,)
# ts = (1, 2, 3, ['a', 'b'])
# ts[3].append('c')
# print(ts) # (1, 2, 3, ['a', 'b', 'c'])
############ if elif else 条件判断
# a = 100
# if a > 10:
#     print("a>10")
# elif a == 10:
#     print("a=10")
# else:
#     print("a<10")

# input_str = input("请输入birth：")
# birth = int(input_str)
# if birth < 2000: 
#     print("00前")
# else: 
#     print("00后")

# width = 80.5
# height = 1.75
# bmi = width / height / height
# if (bmi < 18.5):
#   print('过轻')
# elif (bmi >= 18.5 and bmi < 25):
#   print('正常')
# elif (bmi >= 25 and bmi < 28):
#   print('过重')
# elif (bmi >= 28 and bmi < 32):
#   print('肥胖')
# else:
#   print(' severely obese')

#################### 模式循环 match...case #######################
# age = input('age: ')
# age = int(age)
# match age:
#     case x if x < 10: # age < 10 并将值赋给x
#         print(f' < 10 ,old: {x}')
#     case 10:
#         print('10')
#     case 11 | 12 | 13 | 14 | 15 | 16 | 17:
#         print('11 ~ 17')
#     case _:
#         print('not sure')

# args = ["are", "you", "marry", "me"]
# match args:
#     case ["are"]:
#         print("are")
#     case ["are", o1, *os]:
#         print(f'are {o1} {' '.join(os)}?')
#     case ['you']:
#         print('you')
#     case _:
#         print('not sure')

########## dict 是key-value的映射关系；############
# obj = {'n1': 'one', 'n2': 'two', 'n3': 'three'}
# print(obj['n1'], obj.get('n1'), 'n1' in obj) # one one True
# obj.pop('n1')
# print(obj) # {'n2': 'two', 'n3': 'three'}
# ######### set 是一组key的集合，但不存储value, key是不重复的；######
# a = {1, 1, 2, 3, 3, 6, 6} # 重复元素在set中自动被过滤
# print(a) # {1, 2, 3, 6}
# a.add(7)
# print(a) # {1, 2, 3, 6, 7}
# a.add(7)
# print(a) # {1, 2, 3, 6, 7}
# a.remove(7)
# print(a) # {1, 2, 3, 6}
# b = {2, 3, 5}
# print(a&b) # {2, 3} # 交集
# print(a|b) # {1, 2, 3, 5, 6} # 并集

######### str是不变对象，而list是可变对象。 #######
aa = ['a', 'c', 'b', 'e']
aa.sort()
print(aa) # ['a', 'b', 'c', 'e']
a = 'abc'
print(a.replace('a', 'A'), a) # 'Abc' 'abc'
    