# set  - Collection of unordered items
# ----
#   |-> is not index based
#   |-> is not key:value pair
#   |-> not allows duplicate item

print(type({}))

s = {'K1','K2',10,20,10,10,10,20,10,10,'K1','V1','K2'}
print(type(s),len(s))
print(s)

L = ['data1','data2','data2','data2','data3','data3']
print(len(L))

print(set(L)) # typecast to set

print(list(set(L)))


s={'D1','D2'}
s.add('D3') # setname.add(Single)
s.update(['D4','D5','D3']) # setname.update(collection)
print(s)

s={'D1',10,20,30,40,50}
s.remove(10) # 1
s.discard(30) # 2
s.pop()


print(s)


