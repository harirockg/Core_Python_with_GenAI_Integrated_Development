## Python <---------<DBModule>--------> Database
#
# 1. install db-specific python-module (ex: pip install oracledb)
# ---
# Developement steps:
# ---------------------
#   1. import <DB-Module>
#   2. <DB-Module>.connect(<db-connection params>) ->connection_object
#   3. connection_object.cursor() ->statement_object
#   4. statement_object.execute(SQL)
#   ..
#   5. connection_object.commit()
#   6. connection_object.close()
# --------------------------------------------------


import sqlite3
sqlite3.connect('products.db')



conn = sqlite3.connect('products.db')
sth = conn.cursor()
print(sth.execute("create table product(pid INT,pname TEXT,pcost INT)"))


print(sth.execute("insert into product(pid,pname,pcost) values(101,'pA',1000)"))


print(sth.execute("insert into product(pid,pname,pcost) values(102,'pB',2000)"))
print(sth.execute("insert into product(pid,pname,pcost) values(103,'pC',3000)"))
print(sth.execute("insert into product(pid,pname,pcost) values(104,'pD',4000)"))


va = 105
vb = 'pE'
vc = 5000
print(sth.execute("insert into product(pid,pname,pcost) values(?,?,?)",(va,vb,vc)))



print(sth.execute("select *from product"))



print(sth.fetchone())



print(sth.execute("select *from product"))
print(sth.fetchall())

print(sth.execute("select *from product"))
print(sth.fetchmany(3))


print(sth.execute("select *from product")) # generator
for var in sth:
  print(var)


print(conn.commit())


print(conn.close())


import sqlite3
myconn = sqlite3.connect('products.db')
sth= myconn.cursor()
print(sth.execute("select *from product"))
for var in sth:
  print(var)




