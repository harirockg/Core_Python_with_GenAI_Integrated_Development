# Java Script Object Notation - JSON
# -----------------------------------
# Client --------request--->--------- Server --->----- serverscripts
#                                                       |
#  ---------------------<-------------------------------|
#            response  1. Webpage <html>+{{data}}..</html>
#            response  2. Data Only - JSON
#
# python  ------------------- json
# int,float                   int,float
#  str                        str
# True False                   true false
# None                          nil
# list  <----------------------> array
# tuple ------------------------> array (mutable)
# dict <-------------------------> object {'key':Value}

import json

# from json to python
# json.loads(input_json) ->convert_to python

# from python -> json
# json.dumps(input_python) ->output_to json

d={'K1':('D1','D2','D3'),'K2':[10,20,30],'K3':{'K1':'V1','K2':'V2'}}
print(type(d))

js = json.dumps(d) # convert to json

print(js)

json.loads(js) # convert from json to python

json.dumps(d,indent=2) # convert to json

print(json.dumps(d,indent=2) )

import requests
requests.get('https://api.github.com/users/hadley/orgs')

r = requests.get('https://api.github.com/users/hadley/orgs')
r.headers
r.headers['Content-Type']

pd_data = r.json() # download it ->convert to python

print(type(pd_data))

len(pd_data)

print(type(pd_data[0]))

pd_data[0]['login'] # list of dict