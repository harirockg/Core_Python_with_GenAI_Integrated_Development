# Task
# -------
# Create a new table - emp
#                         |->empID,empName,empDept,empPlace,empCost
# open an existing emp.csv file - read a file content line by line
#  -> split each line into multiple values
#  -> insert splitted output data into DB(Database)
#  -> commit DB
#
# create an interactive user input - read an emp dept from <STDIN>
# search input emp dept details ->fetch the matched records from <DB>
#
# -> Create a new r1.log file - append mode
# -> write empName,empDept,empCost to r1.log file - each field sep by :
# -> close the DB and file.





# import os
# import sqlite3

# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# db_path = os.path.join(BASE_DIR, "company.db")
# csv_path = os.path.join(BASE_DIR, "emp.csv")
# log_path = os.path.join(BASE_DIR, "r1.log")

# conn = sqlite3.connect(db_path)
# cursor = conn.cursor()

# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS emp (
#         empID TEXT UNIQUE,
#         empName TEXT,
#         empDept TEXT,
#         empPlace TEXT,
#         empCost REAL
#     )
# """)

# with open(csv_path, "r") as csv_file:
#     for line in csv_file:
#         line = line.strip()
#         if not line:
#             continue
#         values = line.split(",")
#         cursor.execute(
#             """
#             INSERT OR IGNORE INTO emp (empID, empName, empDept, empPlace, empCost)
#             VALUES (?, ?, ?, ?, ?)
#         """,
#             (
#                 values[0].strip(),
#                 values[1].strip(),
#                 values[2].strip(),
#                 values[3].strip(),
#                 float(values[4].strip()),
#             ),
#         )

# conn.commit()

# target_dept = input("Enter the Employee Department to search: ").strip()

# cursor.execute(
#     """
#     SELECT empName, empDept, empCost 
#     FROM emp 
#     WHERE LOWER(empDept) = LOWER(?)
# """,
#     (target_dept,),
# )

# matched_records = cursor.fetchall()

# if matched_records:
#     with open(log_path, "a") as log_file:
#         for emp_name, emp_dept, emp_cost in matched_records:
#             log_file.write(f"{emp_name}:{emp_dept}:{emp_cost}\n")
#     print(f"Found {len(matched_records)} record(s). Output appended to 'r1.log'.")
# else:
#     print(f"No records found for department '{target_dept}'. Nothing written to 'r1.log'.")

# cursor.close()
# conn.close()






import sqlite3
conn = sqlite3.connect('emp.db')
if not (conn):
  print('DB connection is failed')
  exit()
sth = conn.cursor()
sth.execute("create table emp(eid INT,ename TEXT,edept TEXT,eplace TEXT,ecost INT)")



with open('emp.csv') as fobj:
  for var in fobj:
    eid,ename,edept,eplace,ecost = var.split(',')
    sth.execute('insert into emp(eid,ename,edept,eplace,ecost) values(?,?,?,?,?)',(eid,ename,edept,eplace,ecost))

dept = input('Enter a search dept:')
sth.execute("select *from emp where edept = ?",(dept,))
for var in sth:
  print(var)
  eID,eNAME,eDEPT,ePLACE,eCost = var
  with open('r1.log','a') as wobj:
    wobj.write(f'{eNAME}:{eDEPT}:{ePLACE}\n')

print(conn.commit())
conn.close()



import sqlite3
import json
myconn = sqlite3.connect('emp.db')
sth = myconn.cursor()
sth.execute("select *from emp")
records = list(sth) # generator

##
json_obj = json.dumps(records,indent=4) # python ->json






emp_records = json.loads(json_obj) # json ->python
myconn.close()






# requests
# -> GET operation
import requests
requests.get('https://www.google.com')




'''
>> import requests
>>> r = requests.get('https://www.google.com')
>>> r.status_code
200
>>> if(r.status_code != 200):
...     print('URL download is failed')
...
>>> r.headers
{'Content-Type': 'text/html; charset=ISO-8859-1', 'Date': 'Fri, 11 Dec 2026 09

>>> r.headers['Content-Type']
'text/html; charset=ISO-8859-1'
>>>
>>> web_page = r.text
>>> print(type(web_page),len(web_page))
<class 'str'> 92243
>>>
>>> with open('test.html','w') as wobj:
...     wobj.write(web_page)
...
92243
>>>
'''


import requests


URL = 'https://api.github.com/users/hadley/orgs'
r = requests.get(URL)
r.status_code
r.headers['Content-Type']



py_data = r.json() # web_page = r.text




py_data



'''
#streamlit

import <moduleName>
<moduleName>.member
<or>
from <moduleName> import member
member

###

import Dir1.Dir2.Dir3.modulename
Dir1.Dir2.Dir3.modulename.member


'''




import matplotlib.pyplot
matplotlib.pyplot.plot([1,2,3],[10,5,15])



import matplotlib.pyplot as plt
plt




