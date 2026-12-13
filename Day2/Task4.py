# Task
# Write a python program:
# Create an empty list and display no.of items using len() ->0
# use - while loop - limit is 5
#        - read a deviceName from <STDIN>
#        - append/add input deviceName to an existing list
# display no.of items ->5
# using for loop - display list of devices one by one.
# -----------------------------------------------------------------
devices = [] # empty list
print(f'No.of devices:{len(devices)}')

c = 0
while(c < 5):
  dname = input('Enter a device name:')
  devices.append(dname) # add input data to an existing list
  c = c + 1
print(f'\nNo.of devices:{len(devices)}')
print('List of devices:-')
for var in devices:
  print(var)

# List - Collection of different types of value - index - mutable - []
# |
# Tuple - Collection of different types of value - index - immutable - ()

print(type([]),type(()))


device_info = ('STM32','12V',4590.32,True)
print(type(device_info),len(device_info))

print(device_info[0])
print(device_info[-1])
print(device_info[-2:])

for var in device_info:
  print(var)

v1 = ()
print(type(v1))

v2 = (10) # same as v2 = 10
print(type(v2))

v3 = (10,)
print(type(v3))

v4 = 10,20
print(type(v4))

# Multiple initialization
# -------------------------
# variable1,variable2,variable3,...Vn = Value1,value2,value3..Vn

v1,v2,v3 = 100,'demo1','4KB'
#
print("v1=",v1)
print("v2=",v2)
print("v3=",v3)

emp_info = ['Raj','sales','pune',1000]
ename,edept,eplace,ecost = emp_info

print(ename)
print(edept)
print(eplace)
print(ecost)

# split() - split single data ->multiple values//list

s = '101,raj,sales,pune,1000'
print(type(s),len(s))

s.split(',')

L = s.split(',')

eid,ename,edept,eplace,ecost = s.split(",")

print(f'Emp name is:{ename} working dept is:{edept}')
tax = int(ecost) * 0.18
gs = tax + int(ecost)
print(tax)
print(gs)

L=['Demo1','root','8th Dec 2026']
# "".join(inputList) ->str

",".join(L)
