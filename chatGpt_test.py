############ 实例方法与类方法练习 ########
"""写一个 Counter 类：

每创建一个对象，count + 1

提供一个方法输出当前创建对象的总数
→ 这个方法应该是实例方法？类方法？静态方法？为什么？"""

class Counter:
  count = 0
  def __init__(self):
    Counter.count += 1
  @classmethod
  def getCounter(cls):
    print(cls.count)

counter1 = Counter()
# counter1.getCounter()

"""判断合法年龄（静态方法）

写一个 User 类：

包含属性 name, age

写一个方法判断某个年龄是否合法（大于 0 且小于 120）
→ 这个方法应该是什么类型？"""
class User:
  def __init__(self, name, age):
    self.name = name
    self.age = age
  @staticmethod
  def getPage(name, page):
    if 0<int(page)<120:
      print(f"{name} 的年龄合法")
      return True
    else:
      print(f"{name} 的年龄不合法")
      return False
  
# User.getPage("Tom",1211)

"""从字符串创建对象（工厂方法）

一个字符串 "Tom-20"
写一个类方法 from_string 自动创建 User("Tom", 20)。

问：为什么不能用静态方法？"""
class StringToObj:
  def __init__(self, name, age):
    self.name = name
    self.age = age
    print(f"name: {self.name}, age: {self.age}")
  @classmethod
  def from_string(cls, s):
    name, age = s.split('-')
    return cls(name, age)

# s = StringToObj.from_string("Tom-20")
# print(s.name)

"""计算圆面积

写一个 Circle 类：

radius 为实例属性

声明一个静态方法：pi() 返回圆周率 3.14159

声明一个实例方法：计算面积（需要半径）

为何 pi() 用静态方法？"""
class Circle:
  def __init__(self, radius):
    self.radius = radius

  @staticmethod
  def pi():
    return 3.14159
  def getSizes(self):
    return self.radius * Circle.pi()
  
circle1 = Circle(10)
# print(circle1.getSizes())

"""全局配置管理（类方法）

写一个类 Config：

_mode 为类属性，默认 "dev"

提供方法让外部切换模式（"dev" / "prod"）

对象不需要参与
方法该用哪种类型？"""
class Config:
  _mode = 'dev'
  @classmethod
  def changeMode(cls):
    if cls._mode == 'dev':
      cls._mode = "prod"
    else:
      cls._mode = "dev"
      
    print(cls._mode)
    return cls._mode
c = Config()
# c.changeMode()

"""账号是否合法（静态方法）
写一个 Account 类：
提供静态方法：检查用户名是否只包含字母与数字
判断为什么不适合写成类方法？"""

import re
class Account:
  @staticmethod
  def checkName(name):
    t = re.match(r'^[a-zA-Z0-9]*', name).span()
    # .span() 转为tuple: (0, 3)。匹配的第一个到最后一个，match从第一个字符开始，如果第一个就不符合则返回None
    return t[1] == len(name)
  
isRight = Account.checkName('azx-')
# print(isRight)

"""限定创建对象数量（中等）

创建一个 LimitedCreator 类：

最多允许创建 3 个实例

超过 3 次就禁止创建（返回 None 或报错）

提供一个类属性记录已创建的数量

你应该用类方法？实例方法？静态方法？哪些？"""

class LimitedCreator:
  count =0
  def __init__(self):
    LimitedCreator.count += 1
  @classmethod
  def create(cls):
    if cls.count >= 3:
      print("不能再创建对象了")
      return None
    return cls()
# c1 = LimitedCreator.create()
# c2 = LimitedCreator.create()
# c3 = LimitedCreator.create()
# c4 = LimitedCreator.create()

"""日志工具类（纯工具类）

你要写一个 Logger：

提供 info / error 方法

不需要实例

不访问类属性
→ 应使用什么方法类型？"""

class Logger:
  @staticmethod
  def info(info):
    print(info)
    try:
      print(info["id"])
    except Exception as e:
      Logger.error(e)
  @staticmethod
  def error(err):
    print(f"错误：{err}")
# log = Logger.info({"id": 123})

"""记录所有用户（中等）

写一个 User 类：

每个用户有 name

有一个类属性 users（列表）存储所有用户实例

在 init 里自动加入 users

提供类方法 show_all_names

为什么 show_all_names 不能是静态方法？"""
class User:
  users = []
  def __init__(self, info):
    User.users.append(info)
  @classmethod
  def show_all_names(cls):
    for c in cls.users:
      print(c["name"])
user1 = User({"name": "Tom"})
user2 = User({"name": "Jarry"})
# User.show_all_names()

"""银行账户（综合题）

写一个 BankAccount：

balance 为实例属性

提供实例方法：deposit、withdraw

interest_rate 为类属性

提供类方法：修改全局利率

提供静态方法：判断金额是否为正数

实例属性
account_id：账户唯一标识（字符串）
balance：当前余额（以浮点数表示，初始默认为 0.0）
owner：账户持有人姓名（字符串）

类属性
interest_rate：全局利率（年利率，浮点数，默认 0.01，即 1%）
accounts：类级别的字典或列表，用于记录已创建的所有账户（推荐字典 account_id -> instance）

实例方法
deposit(amount)：存款  amount 必须为正数
成功：更新 balance 并返回一个统一字典格式（见“返回格式”）
失败（例如非法金额）：返回错误格式，不抛出未捕获异常
withdraw(amount)：取款
amount 必须为正数且 amount <= balance
成功：更新 balance 并返回成功格式
失败：返回错误格式（不足余额或非法金额）
get_balance()：返回当前余额（统一格式）

类方法
set_interest_rate(rate)：设置全局利率（rate 为浮点数，例如 0.02）
应校验 rate 合法（非负）
返回设置后的利率或成功信息
get_account(account_id)：根据 account_id 返回对应账户对象或 None

静态方法
is_valid_amount(x)：检查 x 是否是合法金额（正数，非 NaN，不是 Infinite）
format_money(x)：返回格式化金额字符串（例如保留两位小数）——可选但推荐

构造与注册
在 __init__ 中创建账户时应把新账户加入 BankAccount.accounts
如果传入重复 account_id，应拒绝或自动生成（在题目实现中任选一种策略并说明）
返回值与日志约定（统一格式）

成功：
{"status": "ok", "data": <相关数据>}
失败：
{"status": "error", "message": "原因描述"}

在函数内部不要直接 raise 未捕获异常（必须捕获并转换为错误返回），除非是致命实现错误需暴露给调用者（可在注释中说明）

线程安全（加分项）
对 deposit / withdraw 做并发保护（例如使用 threading.Lock）可得加分"""

class BankAccount:
  interst_rate = 0.01
  accounts = [] # 已创建的账户
  def __init__(self, account_id, owner, initial_balance):
    account = BankAccount.get_account(account_id)
    # print(account, account is None,'-----------')
    if account is None:
      self.account_id = account_id
      self.owner = owner
      self.balance = initial_balance
      
      BankAccount.accounts.append(self)
  # 存款
  def deposit(self, amount):
    if not BankAccount.is_valid_amount(amount):
      return {"status": "error", "message": "存款金额必须大于0"}
    # print(self.balance, type(self.balance))
    self.balance += amount
    return {"status": "ok", "data": {"balance": BankAccount.format_money(self.balance)}}
  # 取款
  def withdraw(self, amount):
    if not BankAccount.is_valid_amount(amount):
      return {"status": "error", "message": "取款金额必须大于0"}
    if amount > self.balance:
      return {"status": "error", "message": "取款金额不能大于存款金额"}
    self.balance -= amount
    return {"status": "ok", "data": {"balance":BankAccount.format_money(self.balance)}}
  # 返回当前余额
  def get_balance(self):
    return {"status": "ok", "data": {"balance":BankAccount.format_money(self.balance)}}

  @classmethod
  # 设置全局利率
  def set_interest_rate(cls, rate):
    if rate < 0:
      return {"status": "error", "message": "利率不可为负"}
    cls.interst_rate = rate
    return {"status": "ok", "data": {"interest_rate": cls.interst_rate}}
  # 获得账户对象
  @classmethod
  def get_account(cls, account_id):
    has_account = [a for a in cls.accounts if a.account_id == account_id]
    if len(has_account) > 0:
      # print(has_account[0], '????????????')
      return has_account[0]
    else:
      return None
  # 检查 x是否合法金额
  @staticmethod
  def is_valid_amount(x):
    # print("类型 ",type(x)!= float or x <0, x)
    if (type(x)!=float and type(x)!=int) or x < 0:
      return False
    return True
  # 格式化金额为字符串保留两位小数
  @staticmethod
  def format_money(x):
    return f"{float(x):.2f}"
  
  # ---------- 关键改造：让对象打印变好看 ----------
  def __repr__(self):
    return f"BankAccount(id={self.account_id}, owner='{self.owner}', balance={self.balance})"

a1 = BankAccount("acc-001", "Alice", 100)
# 存款
# print(a1.deposit(50))     # 更新并返回 {"status": "ok", "data": {"balance": 150.0}}
# # 取款
# print(a1.withdraw(30))    # 返回 {"status": "ok", "data": {"balance": 120.0}
# # 查询余额
# print(a1.get_balance())     # {"status": "ok", "data": {"balance": 120.0}}
# # 类方法修改利率
# print(BankAccount.set_interest_rate(0.02))  # {"status": "ok", "data": {"interest_rate": 0.02}}

# # 通过类查找账户
# print(BankAccount.get_account("acc-001"), type(BankAccount.get_account("acc-001")))   # 返回实例或 None

a1 = BankAccount(1, "Tom", 100)
a2 = BankAccount(2, "Jerry", 200)

# print(a1.deposit(50))
# print(a2.withdraw(30))

# print(BankAccount.get_account(1).get_balance())

####### 闭包练习 #########
"""
写一个 make_multiplier(n) 函数，返回一个内部函数 mul(x)，能够计算 x * n。
"""
def make_multiplier(n):
  def mul(x):
    return x * n
  return mul
double = make_multiplier(2)
# print(double(5))  # 输出 10
"""写一个计数器函数 make_counter()，每次调用返回当前累加数值"""
def make_counter():
  x = 0
  def count():
    nonlocal x ### 使用 nonlocal 修饰外面变量。
    x = x+1
    return x
  return count

counter = make_counter()

# print(counter()) # 1
# print(counter()) # 2
# print(counter()) # 3
"""实现一个“命名的记忆器”：使用闭包
保存一个累计值
使用外部传入的名称（如 “score”）"""
def make_adder(s):
  t = 0
  def now(n):
    nonlocal t
    t = n + t
    return f"{s} now={t}"
  return now
adder = make_adder("score")
# print(adder(10)) #score now = 10
# print(adder(5)) # score now = 15 

########### 装饰器 #############
"""写一个简单装饰器 logger，打印函数执行前后的提示"""
def logger(fn):
  def inner():
    print(f"[START] {fn.__name__}")
    fn()
    print(f"[END]  {fn.__name__}")
  return inner
@logger
def say_hi():
    print("hi")

say_hi()
"""写一个带参数的装饰器 tag(prefix)，用于在函数返回的字符串前拼接前缀。"""
from functools import wraps
def tag(prefix):
  def inner(fun):
    @wraps(fun)
    def center():
      print(f"{prefix} {fun()} 内层：{fun.__name__}")
    return center
  return inner
@tag("[INFO]")
def message():
    return "hello"
message()# [INFO] hello
print("message 经过装饰器后的name：",message.__name__) # center
##### 如果想要将name值复制到内层，用@functools.wraps(func)，之后再打印就是正确的message

"""写一个缓存（memo）装饰器，缓存函数结果：
缓存中间结果
大幅提升 fib 性能"""
def memo():
  catch = {}
  def inner(fn):
    @wraps(fn) #保留原函数的元信息(如函数名、文档)
    def wrapper(*args, **kwargs):
      key = f"{args}_{kwargs}"
      if key in catch:
        return catch[key]
      result = fn(*args, **kwargs)
      catch[key] = result
      return result
    return wrapper
  return inner
  
@memo()
def fib(n):
    if n < 2:
        return n
    return fib(n-1) + fib(n-2)
# print(fib(4))

########### 类中的闭包 + 装饰器 ##############
"""在类中实现一个闭包函数"""
class Demo:
  def make_power(self, n):
    # 返回一个函数 power(x) = x^n
    def power(x):
      return x**n
    return power

d = Demo()
square = d.make_power(2)
print(square(5))   # 25

"""写一个类方法级别的装饰器，用来统计调用次数。每次调用 hello，都让 Tools.count += 1。"""
class Tools:
  count = 0

  @classmethod
  def counter(cls, fn):
    @wraps(fn)
    # 装饰器逻辑
    def add():
      cls.count += 1
      return fn()
    return add
  @counter
  def hello():
    print("hello")
t = Tools()
t.hello()