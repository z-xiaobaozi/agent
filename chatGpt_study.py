"""
创建父类 User（保留你之前写的 name、age、introduce、is_adult）

创建子类 Admin，继承 User

给 Admin 增加方法 delete_user()，打印“管理员 {name} 删除了一个用户”

创建 Admin 对象，调用 introduce() 和 delete_user()
"""
class User:
  species = "Homo sapiens" # 类变量
  def __init__(self, name, age):
    self.name = name
    self.age = age
  def is_adult(self):
    if self.age >= 18:
      print("成年人")
    else:
      print("未成年人")
  def introduce(self):
    print(f"大家好，我是 {self.name}，今年 {self.age} 岁。")


"""
在你的 Admin 类中重写 introduce() 方法

打印：大家好，我是管理员 {name}，我可以管理系统用户

创建一个 Guest 子类，也继承 User

重写 introduce()，打印：大家好，我是访客 {name}

创建列表 users = [User("Tom"), Admin("LiLi"), Guest("Anna")]

遍历列表，调用 introduce()

验证多态效果
"""
class Admin(User):
  def delete_user(self):
    print(f"管理员 {self.name} 删除了一个用户")
  def introduce(self):
    print(f"大家好，我是管理员 {self.name}，我可以管理系统用户")

class Guest(User):
  def introduce(self):
    print(f"大家好，我是访客 {self.name}")

# admin = Admin("LiLi", 10)
# admin.introduce()
# admin.delete_user()
# print(User.species)
# user1 = User("用户1", 30)
# print(user1.species)
# user2  = User("用户2", 30)
# user1.species = "Home" # 对象变量
# print(user1.species, user2.species, User.species) # Home Homo sapiens Homo sapiens

# users = [User("Tom", 10), Admin("LiLi", 11), Guest("Anna", 12)]
# for user in users:
#   user.introduce()

############## try except ########
# try:
#   a = 10
#   b = 0
#   result = a / b
#   print(result)
# except ZeroDivisionError:
#   print("不能除以 0")
# finally:
#   print("执行结束")

######### 封装公共的错误 ######
def handle_error(err):
  print(f"[错误] {type(err).__name__}: {err}")
  return {"status": "error", "message": str(err)}

def devide (a, b): 
  try:
    return {"status": "ok", "result": a/b}
  except Exception as e: # 将异常赋值给e
    return handle_error(e)
  
# print(devide(10, 0))

###### as的三种用法 ##########
with open("./notes.txt", "r") as f:
  # print(f.read())
  pass

# import traceback as a # 给traceback 起名a


########## 自定义一种所有api都可能抛出的错误
class ApiError(Exception):
  def __init__(self, message, code=400):
    self.message = message
    self.code = code
    super().__init__(message)

def load_user(userid):
  if userid <= 0:
    raise ApiError("用户ID必须大于0", 400)
  
# try:
#   load_user(-1)
# except ApiError as e:
#   print(f"API错误：{e.message}, 状态码：{e.code}")

############ Fastapi提供全局异常处理 ###########
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
app = FastAPI()

@app.exception_handler(Exception)
async def all_exception_handler(request: Request, exc: Exception):
  return JSONResponse(
    status_code=500,
    content={"error": type(exc).__name__, "message": str(exc), "fail": True}
  )

@app.get('/')
def read_data():
  n = 10/0
  all_exception_handler()
  return  {"message": "hello world"}
### 运行api的是 uvicorn xxx:app --reload   # xxx：.py文件名

############## 公共错误的封装示例 ############
def handle_error(err):
  print({"status": "error", "message": str(err)})
  return {"status": "error", "message": str(err)}
def square(n):
  try:
    return {"status": "ok", "data": int(n)}
  except Exception as e:
    return handle_error(e)
  
# square('abc')
class MathTool:
  def __init__(self, n):
    self.n = n
  def handle_error(self, msg):
    err = str(msg)
    print({"status": "error", "message": err})
    return {"status": "error", "message": err}
  def square(self):
    try:
      return {"status": "ok", "data": self.n * self.n}
    except Exception as e:
      return self.handle_error(e)
# print(type(1) == int)

# tool = MathTool("10")
# print(tool.square())

###### 类属性与实例属性 ##############
"""写一个类：Counter

功能要求：

所有 Counter 对象共享一个计数器（类属性 count）

创建一个对象时，count + 1

每个对象有一个 id（实例属性）

创建三个对象后，打印 count = 3"""
class Counter:
  count = 0
  def __init__(self, id):
    self.id = id            # 每个对象独有
    Counter.count += 1      # 全局计数
    print(f"创建对象：{id}，当前总数 = {Counter.count}")

  @classmethod
  def show_count(cls):
    print(cls.count)

  @staticmethod
  def is_valid_id(x):
    return type(x) == str

count1 = Counter('12')
count2 = Counter('aa')
count3 = Counter('ab')
Counter.show_count()
(print(Counter.is_valid_id('123')))