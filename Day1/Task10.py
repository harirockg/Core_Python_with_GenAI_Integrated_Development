# bytes - python 3.x
# ------
#  |-> Collection of ASCII code
#  |-> immutable ; index; slicing
#  |-> b'' Vs ''
#      ---
v = b'Abc'
print(type(v))
print(v[0])
print(v[-1])

for var in v:
    print(var)

    v.decode() # convert to str

    msg="This is test message device-A"
print(type(msg),len(msg))

msg.encode()
