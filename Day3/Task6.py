# Functional programming
# ---------------------------
# 1. lambda
# 2. list comprehension
# 3. iterator,generator
# 4. map,filter <== functionalCode

L = []
def f1(a):
  return a+100

for var in [10,20,30,40,50]:
  r = f1(var)
  L.append(r)
print(L)
#-------------------------- procedure style
print(list(map(lambda a:a+100,[10,20,30,40,50]))) # functionalStyle




