# Decorator
# -------------
# WebDeveloper -------------> cusA
# Home AboutUs products Contactus  ---> live
# |
# after 3 months
# Home AboutUs products news Contactus  ---> live
#                |->P1   |->City1
#                        |->City2
# ...
#

def f1(arg):
  def f2(*args,**kwargs):
    arg()
  return f2

def app1():
  print("<h1>App1 features</h1>")

app1=f1(app1)
print(app1())




@f1
def app2():
  print("This is App2 features")

print(app2())
'''
app1 = f1(app1)
app1()
'''





print(app1())
