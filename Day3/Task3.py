# Function
# ------------
# Code block - set of statements/code/instruction
# Code reusable
# 1. function definition
#  ----------------------
#  def functionName():
#       ......
# def <-- keyword
# ---
# 2. function call - to invoke a definition
# functionName()

fobj = open('r1.log','r')
s1 = fobj.read()
fobj.close()
print(s1)
print('other operation-1')
fobj = open('r1.log','r')
s1 = fobj.read()
fobj.close()
print(s1)
print('next operation-2')
print('End of the line')

def f1():
  fobj = open('r1.log','r')
  s = fobj.read()
  fobj.close()
  print(s)

f1()
print('other operation-1')
f1()
print('Next operation-2')
print('End of the line')

fobj = open('r1.log','r')
s1 = fobj.read()
fobj.close()

fobj = open('r2.log','r')
s2 = fobj.read()
fobj.close()

fobj = open('emp.csv','r')
s3 = fobj.read()
fobj.close()

def f1(fname):
  fobj = open(fname,'r')
  s = fobj.read()
  fobj.close()
  print(s)

f1('r1.log') # 1st call
print('other operation-1')
f1('r2.log') # 2nd call
f1('emp.csv') # 3rd call
print('Next operation-2')
print('End of the line')


def f1(a1,a2): # Required Arguments
  print("a1=",a1,"a2=",a2)

# f1() TypeError: f1() missing 2 required positional arguments: 'a1' and 'a2'
# f1(100) TypeError: f1() missing 1 required positional argument: 'a2'
# f1(10,20,30) TypeError: f1() takes 2 positional arguments but 3 were given
f1(100,200)
f1('Data1',True)
f1([],[])



def f1(a1=True,a2=100): # default arguments
  print("a1=",a1,"a2=",a2)

f1()
f1(450)
f1(15,25)
#f1(1,2,3) TypeError: f1() takes from 0 to 2 positional arguments but 3 were given



# L = []
# L.append('data1')
# L.append(['D1','D2'])
# # L.append() # Error
# # L.append("D1","D2") # Error
# ####
# L.pop(1)
# L.pop()

# # def pop(index = -1):
# #

# L.pop(1,2) # Error

def f1(a1,a2,a3,a4=True,a5='data'):
  print("OK")


f1(10,20,30)



# def f1(a1,a2,a3,a4=True,a5):
#   print("OK")


# import re
# help(re.search)

# help(re.sub)



L = ['csh','tcsh','ash','psh','bash']
L.sort()


print(L)

L = ['csh','tcsh','ash','psh','bash']
L.sort(reverse=True) # keyword argument



print(L)

for var in ['D1','D2','D3']:
  print(var)


for var in ['D1','D2','D3']:
  print(var,end=' ')



def f1():
  global app,port
  app = 'fastApi'
  port = 8000

def f2():
  print('From f2 block:')
  print(f'App name {app} port:{port}')

def f3():
  print(f'running port number:{port}')

f1()
f2()
f3()



def fx():
  myApp = 'Flast-CRM'
  return myApp

rv = fx()
print(rv)


# myApp # this is not a global variable


def fx():
  v = 10
fx()



fx() == None



def fx():
  return "D1","D2"
fx()


L = []

def f1(a):
  if(a >50):
    return a+100

for var in [51,52,53,10,20,30]:
  r = f1(var)
  L.append(r)

print(L[-3:])
print(L)


# ! cat /etc/netconfig


