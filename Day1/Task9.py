# Task
# read a n value from <STDIN>
# test - input n value is numerical string ->type cast to int
#                                        -> do simple arithmetic
#                                        -> display result
#                        |->NOT numerical string
#                                   |->input string is not number Type
#
# isdigit()
# ----------//method

n = input('Enter n value:')
if n.isdigit():
    n = int(n) + 100
    print(f'Updated n value:{n}')
else:
    print('Sorry given n value :{n} is not a digit')
    n = input('Enter n value:')
if n.isdigit():
    n = int(n) + 100
    print(f'Updated n value:{n}')
else:
    print(f'Sorry given n value :{n} is not a digit')
    s = 'python'
s.upper()
s

s = 'data\n'
s.strip()
s

s = 'data\n'
s = s.strip()
print(s)

s

print(type(None))

if(print('Hello')):
    print("Yes")
else:
    print("No")
