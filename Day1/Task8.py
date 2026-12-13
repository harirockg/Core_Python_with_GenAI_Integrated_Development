# Python - String
# ------------------
# str '' <or> ""
# Collection of chars
# index based [index] ->singleChar
# supports slicing - range / group of chars
# immutable
s='python' # s | p | y | t | h | o | n |
#          | 0 | 1 | 2 | 3 | 4 | 5 | <== index
print(s[0])
print(s[3])
print(s[5])
print(s[6])

# supports slicing - range / group of chars
#
# stringVariable[n:m]
#              |__ from nth index to m-1 index

s='python' # s | p | y | t | h | o | n |
#          | 0 | 1 | 2 | 3 | 4 | 5 | <== index
print(s[1:4])

print(s[1:]) # from 1st index to till end of the index

print(s[:1]) # from 0th index

s='python' # s | p | y | t | h | o | n |
#          | 0 | 1 | 2 | 3 | 4 | 5 | <== index ---> -->
#          |-6 |-5 |-4 |-3 |-2 |-1 | <== index --<--<--

s[-1]

# string methods
# ------------------
# function Vs method
# --------    ------
# |           |__ object.functionCall - OOPs
# directCall - Procedure style

s = 'python'
s.upper() #
"ABC".lower()
"ABC".title()
"ABC".isupper()  # obj.isXYZ() ->bool

help(str)
s1 = '45'
s2 = 'abc'
print(type(s1),type(s2))
print(int(s1) + 100)
int(s2)
s1.isdigit()
s2.isdigit()
help(str.isdigit)
s = 'data'
s.strip()
# type(s) -> determine the type -> <class 'str'>
# help(str.strip) <or> help(s.strip)
help(str.strip)
s = 'data\n'
s.strip()
s = 'data\t'
s.strip()
s = 'data '
s.strip()
s = 'data:'
s.strip()
s.strip(':')
model = input('Enter a llm model name:')
if(len(model) == 0):
    print('Sorry your not entered anything')
else:
    print(f'Input model name is:{model}')

# help(str.count)
model.count("gemma2b")

model.count("xyz")

model = input('Enter a llm model name:')
if(len(model) == 0):
    print('Sorry your not entered anything')
else:
    print(f'Input model name is:{model}')

# Vs

if(model):
    print(f'Input model name is:{model}')
else:
    print('Sorry your not entered anything')
