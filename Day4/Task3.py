'''
     +-------------------+
     | [   ]    [] []    |
     |        (WHITE)    |   <== blueprint sheet - class
     |                   |
     +-------------------+

+--------------+    +--------------+
| [  ]  [ ] [] |    | [ ] [ ] []   |
|   (WHITE)    |    |  (WHITE)     |  .....    Building-N
+--------------+    +--------------+
 Building-1          Building-2
 1st Block           2nd Block
 0x1234              0x4567

'''




class box:
  bid = 101

print(box)
print(box())
print(box())



class box:
  bid = 101


obj1 = box()
obj2 = box()
print(obj1.bid)
print(obj2.bid)

box.bid = 505 # using className
print('')
print(obj1.bid)
print(obj2.bid)



obj1.bid = 'B-123' # object basedinitialization
print(obj1.bid)



print(obj2.bid)



box.bid =303 # using classname



print(obj1.bid)
print(obj2.bid)



obj2.bid = 'B-345' # object based initialization



box.bid = 404
print(obj1.bid)
print(obj2.bid)



