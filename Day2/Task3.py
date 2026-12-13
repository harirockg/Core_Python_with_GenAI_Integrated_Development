# listName.pop(index) -> removedValue
# listName.pop() -> removeLastIndexValue
#  -- Vs
#  del(ListName[index]) ->None

v = 'i likes python'
v.replace('python','java')

print(v)
v = v.replace('python','java')

s='hello'
del(s) # OK  Vs del(s[1]) ->Error

L=['Unix','Winx']
print(len(L)) # 2

# How to Add new item to an existing list?
#  1. ListName.append(value) ->None
#  2. ListName.insert(index,value) ->None
L.append('DEB15')
L.append('OL5')
print(L)

L.insert(1,'Qnx')