import mysql.connector
 
mydb = mysql.connector.connect(
  host="192.168.40.159",       # 数据库主机地址
  user="root",    # 数据库用户名
  passwd="root"   # 数据库密码
)
 
print(mydb)
mycursor = mydb.cursor()
 
mycursor.execute("CREATE DATABASE runoob_db")