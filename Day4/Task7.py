# '''
# class DBI:
#   def connect(self,...):
#     '''DB Connection '''
#   def method1(self):
#     '''Query1'''
#   def method2(self):
#     '''Query2'''

# obj = DBI()
# obj.connect(.....)
# obj.method1()

# objX = DBI()
# objX.method1() <=== in OOPs - Valid Call
#          <------------in DB - Error
# '''


# Python pre-defined class attributes
#       ------------------------------
#       |-> __<name>__
'''
>> class box:
...     def method1(self):
...         print("This is non-constructor")
...
>>> box()
<__main__.box object at 0x0000022E4C5178C0>
>>>
>>> obj = box()
>>> obj.method1()
This is non-constructor
>>>
>>> class box:
...     def __init__(self):
...         print("This is constructor")
...
>>> box()
This is constructor
<__main__.box object at 0x0000022E4C517CB0>
>>> class box:
...     def __init__(self,a1,a2):
...         print(a1,a2)
...
>>> obj = box(10,20)
10 20
>>> objX = box()
Traceback (most recent call last):
  File "<python-input-15>", line 1, in <module>
    objX = box()
TypeError: box.__init__() missing 2 required positional arguments: 'a1' and 'a2'
>>>
'''


class Enrollment:
  def __init__(self,en,edb,ebg):
    self.emp_name = en
    self.emp_DOB = edb
    self.emp_Bgroup = ebg
    print('Enrollment is done')
  def display(self):
    print(f'Emp name is:{self.emp_name}')
    print(f'DOB:{self.emp_DOB} BloodGroup:{self.emp_Bgroup}')

obj1 = Enrollment('Arun','1st Jan','A+')
print(obj1.display())


var = 10
print(type(var))


print(int())



i = int(15)
print(i)


i = int(15)
print(i)


# class int:
#    def __init__(self,a=0):
#       self.a = a

i = 15
j = int(15) # oop style
print(i,type(i))
print(j,type(j))


s1 = 'Hello'
s2 = str('Hello')
print(s1,type(s1))
print(s2,type(s2))


print(list())

print(tuple())


print(dict())

s = set()
print(type(s),len(s))

