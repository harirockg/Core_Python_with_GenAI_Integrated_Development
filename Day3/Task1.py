#Recap - dict
d = {'K1':'V1','K2':'V2'}
# print(d['K1'])
# print(d['k1']) #error


# dictname.get(inputKey) -> Value / None
# -----------------------------------------
print(d.get('K1'))
print(d.get('k1'))

# To add new data to an existing dict
# dictname['newKey'] = value
#  <or>
# dictname.setdefault('newKey',value)
print(d)
print(d.setdefault('K3','V3'))
print(d)


for var in d:
  print(var,end=' ') # get list of keys

# <or>
# dictname.key() -> list of keys
print(d.keys())


print(d.values())
print(d.items())
#d.pop(inputKey) ->removedValue