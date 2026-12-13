# lambda
# -----------
# 1. lambda - python keyword
# 2. |->unamed function
# 3. function call with args and return value
#    ------------------------------------------
# 4. lambda <list of args>:basicOperation
#
def f1(a1,a2):
  return a1+a2
print(f1(10,20)) # named function call with args




f2 = lambda a1,a2:a1+a2
print(f2(10,20)) # unnamed functioncall with args




def f3(a1):
  return a1 * 0.18

print(f3(1500))




f4 = lambda a1:a1 *0.18
print(f4(1500))



f5 = lambda a:a.upper()
print(f5('welcome'))



def F5(a):
  return a.upper()

print(F5('welcome'))



f6 = lambda a1,a2: a1 >a2
print(f6(150,45))



print(f6(45,500))



def fx(a):
  if(a >100 and a<200):
    return a+100
  elif(a >500 and a <600):
    return a+500
  else:
    return a+1000



f7 = lambda a1:fx(a1) # like nested function call




print(f7(150))





import math
def fy(a):
  return math.sin(a)

print(fy(30))





FY = lambda a:math.sin(a)
print(FY(30))




def fz(a):
  return a.split(':')
print(fz('root:x:bin:bash'))


FZ=lambda a:a.split(':')
print(FZ('root:x:bin:bash'))



