# dict - Collection of items - key:value // data
# ----
#  |-> NOT index based
#  |-> mutable
#  |-> dict key must be unique ; value can duplicate
#  |-> {}
#  |-> dictName = {'Key1':Value,'Key2':Value,'Key3':Value}
#                   -----------|------------|------------
#   +-----------------+
#   |  Key   |  Value |
#   +-----------------+
#   |        |        |
#   +--------|--------+
#   |        |        |
#   +-----------------+
#   |        |        |
#   +-----------------+

# os env - dict
# system property data - dict
# webscrabing,online form - dict
# JSON object - dict
# metadata - dict



emp = {'eid':123,'ename':'Raj','edept':'sales'}
print(type(emp))
print(len(emp))


print(emp['eid'])

# print(emp['Eid'])


for var in emp:
  print(var) # list of keys

# emp['eid']
# dictName['Key'] ->Value
for key in emp:
  print(emp[key]) # value

for key in emp:
  print(f'{key} - {emp[key]}')

