# # __init__
# # __del__
# # __str__
# '''
# >>> class box:
# ...     def method1(self):
# ...         print("This is non-constructor")
# ...
# >>> box()
# <__main__.box object at 0x0000022E4C5178C0>
# >>>
# >>> var = 10
# >>> print(var)
# 10
# >>> del(var)
# >>>
# >>> class box:
# ...     def __init__(self):
# ...         print("Welcome")
# ...     def __del__(self):
# ...         print("Thank you")
# ...         del(self)
# ...
# >>> obj = box()
# Welcome
# >>> del(obj)
# Thank you
# >>> obj = box()
# Welcome
# >>> exit()
# Thank you

# C:\Users\karth>
# '''





class box:
  def __init__(self,a):
    self.a = a
  def __str__(self):
    return self.a

obj1 = box('Hello')
print(str(obj1)) # obj1.__str__()



# obj2 = box(45)
# print(str(obj2)) # error



class box:
  def __init__(self,a):
    self.a = a
  def __str__(self):
    return str(self.a)




obj2 = box(45)
print(str(obj2))


class product:
  pid = 101
  pname = 'Laptop'
  def f1(self):
    pass

print(product.__dict__)





class box:
  def __init__(self):
    print("Hello")

obj = box()
# obj()
# # obj() TypeError: 'box' object is not callable. #error



print(callable(obj))



def f1():
  print("Hi")

print(callable(f1))



print(type(f1))


print(f1() )# obj()


print(f1.__call__())




class box:
  def __init__(self):
    self.a = "Hello"
  def __call__(self):
    return self.a

obj = box()
print(callable(obj))


print(obj())