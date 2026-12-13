# OOPs
# -------
# class
# object
# methods
# inheritance

# class - type
# attributes


# class className:
#    attributes

# python user defined class is mutable
#                             ---------
# using className - we can access class attributes
#




class product:
  pid = 101
  pcost = 990.32
  pstatus = True

print(type(product))
print(type(int),type(float),type(list),type(bool))




print(product.pid)
print(product.pcost,product.pstatus)


# print(product.Pid) #error

# print(Pid) # direct approach error




class product:
  pid = 101
  pcost = 990.32
  pstatus = True

print(product.pid)
product.pid = 505 # we can modify an existing attribute - value
print(product.pid)




# print(product.vendor) #error



product.vendor = "cisco" # creating new attribute to an existing class



del(product.pid) # we can delete an existing attribute




class box:
  box_id = 105

print(box.box_id) # 105

box.box_id = 505
print(box.box_id) # 505

box.box_id = 'B123'
print(box.box_id) # 'B123'
print(box.box_id) # 'B123'





print(box.box_id)









