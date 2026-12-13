# iterator
# ---------//object
#
s = 'hello' # | h | e | l |l |o |
#             |_________________|
print(iter(s))





# s = 'hello'
# obj = iter(s)
# #
# # 1.manual -> next(obj) ->Value... StopIteration
# # 2.automatic -> for loop
# # 3. typecast to list
# print(next(obj))
# print(next(obj))
# print(next(obj))
# print(next(obj))
# print(next(obj))
# print(next(obj))



s = 'hello'
obj = iter(s)
for var in obj:
  print(var)





fobj = open('emp.csv','r')
for var in fobj:
  print(var.strip())




s = 'hello'
obj = iter(s)
print(list(obj))




fobj= open('emp.csv','r')
print(list(fobj))






fobj = open('emp.csv')

d = {}

d['CSV'] = list(fobj)




