devices = [{'id':'R1','name':'routerA','config':'/etc/f1'},
           {'id':'R2','name':'routerB','config':'/etc/f2'},
           {'id':'R3','name':'routerC','config':'/etc/f3'}]

# Q1. determine the devices type
# display /etc/f2 file
# modify  /etc/f3 -> /etc/lib/f3.cfg
# add new key called device status - initialize bool value
#

print(type(devices))
print(devices[1]['config'])
devices[2]['config'] = '/etc/lib/f3.cfg'
print(devices)

D1 = {'config':['/etc/f1','/etc/f2','/etc/f3']}
##
## dict of list
print(D1['config'][1])

D2 = [{'config':'/etc/f1'},{'config':'/etc/f2'},{'config':'/etc/f3'}]
#
## list of dict
print(D2[1]['config'])
