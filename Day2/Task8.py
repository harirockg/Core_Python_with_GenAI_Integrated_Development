T = ([],[])    # tuple of list
print("A:",len(T)) # 2
T[0].append('D1')
T[0].append('D2')
T[0].append('D3')
T[0].append('D4')
T[0].append('D5')
print("B:",len(T)) # 2

print(T)

T[0][1] = 'Demo2' # OK
print(T)

# T[0] = 'Demo2' # Error




# Tuple of Tuple

infra1 = ('Linux','bash','root','16Gb-RAM','i5')
infra2 = ('OL5','KSH','userA','8Gb-RAM','i3')
infra3 = ('OL6','TCSH','userB','8Gb-RAM','i7')

infra = (infra1,infra2,infra3)
print(infra)

print(infra[1][2])