# Regular expression
# -----------------------
# Search
# Substitute
# Split
# --------// regx operations
# in python -> re module
#
# Search ->  re.search() -> re.search('pattern_str','input_str',re.I) -> <object>/None


import re
re.search('sales','101,raj,sales,pune')


re.search('prod','101,raj,sales,pune')


if re.search('sales','101,raj,sales,pune'):
  print('Yes - Given pattern is Matched')
else:
  print('Sorry - Given pattern is not-matched')


if re.search('prod','101,raj,sales,pune'):
  print('Yes - Given pattern is Matched')
else:
  print('Sorry - Given pattern is not-matched')


re.search('SALES','101,raj,sales,pune')


re.search('SALES','101,raj,sales,pune',re.I)


re.search('sales','101,raj,sales,pune,sales,sales,sales')


re.findall('sales','101,raj,sales,pune,sales,sales,sales')






# Regx chars
# ------------
# 1. Basic Regular Expression (BRE) - Single pattern
# --------------------------------------------------------
#   ^  $  ^pattern$  ^$ . .* [] ^[] []$  [^]

# ^  ->  ^pattern
# $  ->   pattern$
# 2. Extended Regular Expression (ERE) - Multiple pattern
#   | ()  +  {}


re.search('^sales','101,raj,sales,pune')

re.search('^sales','101,raj,sales,pune')



re.search('^l','list of sales emps')



re.search('sales$','asfasdfsfasfsfsadfasdfassfasfs sales')


re.search('sales$','asfasdfsfasfsfsadfasdfassfasfs sales,')




'''
>>> files = ['a.html','demo.c','app.py','service.py','ab.c']
>>>
>>> import re
>>> for var in files:
...    if re.search('py$',var):
...       print(var)
...
app.py
service.py
>>> for var in os.listdir('.'):
...    if re.search('pdf$',var):
...       print(var)
...
attention.pdf
Img-Activitypage.pdf
nmcli_examples.pdf
>>>
'''



s = 'langchain is a genai development framework'
print(re.findall('....$',s))




print(re.findall('...dev...',s)) #   <CHAR><CHAR><CHAR><dev><CHAR><CHAR><CHAR>



print(re.findall('dev.*',s))



re.search('prod|sales|devops','101,raj,sales,pune')


# re.sub(oldpattern,replace,inputString)
s = '101,raj,sales,pune,1000'
re.sub('sales','prod',s)



re.sub('pune','Hyderabad',s)



re.sub('Bglore','Hyderabad',s)



def connect(args):
  class Connection:
    def __init__(self,args):
      self.args = args
    def method1(self):
      return "Query-1"
    def method2(self):
      return self.args,"STDOUT"
  obj = Connection(args)
  return obj




myobj = connect('connection-dsn')
myobj.method1()



myobj.method2()
