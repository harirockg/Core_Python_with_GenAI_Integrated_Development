def f1():
  print('Hello')

print(type(f1))


print(f1())


# f1(10) TypeError: f1() takes 0 positional arguments but 1 was given


class box:
  def f1():
    print('Hello')
obj = box()
print(type(obj.f1))
# obj.f1() TypeError: box.f1() takes 0 positional arguments but 1 was given



# obj.f1() --> f1(obj)
# obj.f1(10,20) -------> f1(obj,10,20)




class box:
  def f1(self):
    print("self=",self)

obj1 = box()
print("obj1=",obj1)
obj1.f1() # f1(obj1)
print('')
obj2 = box()
print("obj2=",obj2)
obj2.f1() # f1(obj2)




class product:
  pcost = 100.0
  def f1(self,pc):
    print("B:",self.pcost) # 100.0
    self.pcost = pc # self.pcost =500

obj1 = product()
print("A:",obj1.pcost)   # 100.0
obj1.f1(500) # f1(obj1,500)
print("C:",obj1.pcost)   # 500




class Enrollment:
  emp_name = ''
  emp_DOB = ''
  emp_Bgroup = ''
  def initialization(self,en,edb,ebg):
    self.emp_name = en
    self.emp_DOB = edb
    self.emp_Bgroup = ebg
    print('Enrollment is done')
  def display(self):
    print(f'Emp name is:{self.emp_name}')
    print(f'DOB:{self.emp_DOB} BloodGroup:{self.emp_Bgroup}')




