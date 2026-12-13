# in html
# Enter a login: <input type="text" name="n1"> ...
# |              _____________
# Enter a login :|____leo_______|
#         ..
#  (Sumit)
#    |---------------------------> {'n1':'leo'}
#                                  ==============

# How to modifi an existing dict data
# dictName[oldKey] = UpdateValue
#
d={'K1':100,'K2':1.44,'K3':'demoA','K4':True}
print(d)

d['K2'] = "/etc/networks" # modification
print(d)




# dictName[oldKey] = UpdateValue  - modification
# Vs
# dictName[newKey] = Value        - adding new data

print(d)

d['K2'] = '/var/log/r1.log' # modification
d['K5'] = '10.20.30.40'     # adding new data

print(d)





# To delete nth record from dict
# dictname.pop(inputKey) ->removedValue
#
d.pop('K3')
print(d)



# 'inputKey' in dictName ->bool
print('K1' in d)
print('K3' in d)




devices = {} # empty dict
print(f'No.of devices:{len(devices)}')

c = 0
while(c < 5):
  K = input('Enter a device ID:')
  dname = input('Enter a device name:')
  if dname in devices:
    print(f'Sorry the device {dname} is already exists')
    continue
  else:
    devices[K] = dname # add input data to the dictionary
  c = c + 1
print(f'\nNo.of devices:{len(devices)}')
print('List of devices:-')
for key in devices:
  print(f'{key} - {devices[key]}')
e1 = {'eid':[101,102,103],
      'ename':['Mr.A','Mr.B','Mr.C'],
      'edept':('sales','prod','devops'),
      'eplace':{'p1':'pune','p2':'bglore','p3':'hyderabad'}}
print(type(e1))
print(e1)

print(e1['eid'][0])
print(e1['ename'][0])
print(e1['edept'][0])
print(e1['eplace']['p3'])
#--------- =========
#    [key][nestedValue]
#