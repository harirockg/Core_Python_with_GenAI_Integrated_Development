# [Instance-Host]
#  - OS name
#  - vm.cfg
#  - IPAddress
#  - portNumber

# list of dict

# dict of list

# # 1. List of Dicts
# hosts_list = [
#     {"OS name": "Linux", "vm.cfg": "/etc/vm1.cfg", "IPAddress": "10.0.0.1", "portNumber": 22},
#     {"OS name": "Windows", "vm.cfg": r"C:\vm2.cfg", "IPAddress": "10.0.0.2", "portNumber": 3389}
# ]

# print(hosts_list[0]["IPAddress"])  # 10.0.0.1



# # 2. Dict of Lists
# hosts_dict = {
#     "OS name": ["Linux", "Windows"],
#     "vm.cfg": ["/etc/vm1.cfg", r"C:\vm2.cfg"],
#     "IPAddress": ["10.0.0.1", "10.0.0.2"],
#     "portNumber": [22, 3389]
# }

# print(hosts_dict["IPAddress"][0])  # 10.0.0.1



hosts = [{'os':'RHL5','config':'vm.cfg','IP':'10.20.30.40','port':9091},
         {'os':'RHL6','config':'vm.cfg','IP':'10.20.30.50','port':9092},
         {'os':'RHL9','config':'vm.cfg','IP':'10.20.30.60','port':9093}]
print(hosts)


hosts.append({'os':'OL8','config':'vm.cfg','IP':'10.20.33.33','port':5051})
print(hosts)

## dict of list
hosts = {'os':['RHL5','RHL6','RHL9'],
         'config':['vm.cfg','vm.cfg','vm.cfg'],
         'IP':['10.20.30.40','10.20.33.44'],
         'port':[9091,9092,9093,5051]}
print(hosts)

hosts = {}
hosts['VM1']={'os': 'RHL5', 'config': 'vm.cfg', 'IP': '10.20.30.40', 'port': 9091}
hosts['VM2']={'os': 'RHL6', 'config': 'vm.cfg', 'IP': '10.20.30.50', 'port': 9092}
hosts['VM3']={'os': 'RHL9', 'config': 'vm.cfg', 'IP': '10.20.30.60', 'port': 9093}
print(hosts)

import pprint
pprint.pprint(hosts)

d={}
d['K1']=[{'K1':['url1','url2','url3','url4'],'K2':{'K1':['D1','D2']}}]
d['K2']=100
d['K3']={'K1':{'K1':{'K1':['bash','ksh']}}}
print(d)

import pprint
pprint.pprint(d)

pprint.pprint(d['K1'])