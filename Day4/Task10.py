# Inheritance
# --------------
# ISA



class product:
  pname = 'pX'

class customer:
  cname = 'cusA'

objP = product()
print(objP.pname)

# objP.cname # Error -> AttributeError



# class childName(ParentClass):  Vs    def functionName(arguments):
# -----  =======  -----------         ---- ============ ----------
#



class product:
  pname = 'pX'

class customer(product): # single inheritance
  cname = 'cusA'

Cobj = customer()
print(Cobj.pname,Cobj.cname)





class product:
  pname = 'pX'
  pid = 'P123' # product ID

class customer(product): # single inheritance
  cname = 'cusA'
  pid = 45 # pin number

Cobj = customer()
print(Cobj.pname,Cobj.cname)
print(Cobj.pid)



class product:
  pname = 'pX'
  pid = 'P123' # product ID

class customer(product): # single inheritance
  cname = 'cusA'
  pid = 45 # pin number
  var = product.pid # we can access parent class attribute

Cobj = customer()
print(Cobj.pname,Cobj.cname)
print(Cobj.pid)
print(Cobj.var)




class product:
  def display(self):
    print('display product details:-')

class customer(product):
  def report(self):
    print('Customer repot')

Cobj = customer()
print(Cobj.display())
print(Cobj.report())




class product:
  def display(self):
    print('display product details:-')

class customer(product):
  def display(self):
    print('display customer details:-')

Cobj = customer()
print(Cobj.display())
print(Cobj.display())



class product:
  def display(self):
    print('display product details:-')

class customer(product):
  def display(self):
    print('display customer details:-')
    super().display() # from python 2.7 updated - Invoking parent class display

Cobj = customer()
print(Cobj.display())



class product:
  def __init__(self):
    print('display product details:-')

class customer(product):
  def display(self):
    print('display customer details:-')


Cobj = customer()
print(Cobj.display())




# file: ab.py
# ---------------
class product:
  def __init__(self):
    print('display product details:-')

# file: demo1.py
# --------------------
import ab
class customer(ab.product):
  def display(self):
    print('display customer details:-')
#--------------------------------------------
import demo1
Cobj = demo1.customer()
print(Cobj.display())




class Pa:
  pass

class Pb():
  pass

class C1(Pa,Pb): # multiple inheritance
  pass




class Pa:
  pass
class Pb(Pa):
  pass
class Pc(Pb):
  pass
# --------------- Multilevel inheritance




# int float ....  - object
#                   -------//class

# python <2.6
class box(object):
  i = 10



class box:
  pass
print(box.__mro__)





class Product:
  pass

class Customer(Product):
  pass

print(Customer.__mro__)




class Pa:
  pass
class Pb(Pa):
  pass
class Pc(Pb):
  pass

print(Pc.__mro__)




