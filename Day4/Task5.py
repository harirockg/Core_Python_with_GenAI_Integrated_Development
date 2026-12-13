# # Define the Enrollment class with Blood_Group added
# class Enrollment:
#     Name = ""
#     DOB = ""
#     Blood_Group = ""

# # Create the first object and assign values
# obj1 = Enrollment()
# obj1.Name = 'Leo'
# obj1.DOB = '1st Jan'
# obj1.Blood_Group = 'O+'

# # Create the second object and assign values
# obj2 = Enrollment()
# obj2.Name = 'Anu'
# obj2.DOB = '2nd Feb'
# obj2.Blood_Group = 'A+'

# # Display the details of both objects
# print("Student 1:", obj1.Name, "| DOB:", obj1.DOB, "| Blood Group:", obj1.Blood_Group)
# print("Student 2:", obj2.Name, "| DOB:", obj2.DOB, "| Blood Group:", obj2.Blood_Group)
# # ```[cite: 1]





# ### Output:
# ```text
# Student 1: Leo | DOB: 1st Jan | Blood Group: O+
# Student 2: Anu | DOB: 2nd Feb | Blood Group: A+



#other way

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



e1 = Enrollment()
e1.initialization('Anu','1st Jan','A+')

e2 = Enrollment()
e2.initialization('Leo','2nd Feb','O+')


print(e1.display())



print(e2.display())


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

eobj = Enrollment()
print(eobj.display())




