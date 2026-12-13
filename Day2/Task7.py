# List of List  -> [[],[],[],...[]]
# List of Tuple -> [(),(),(),(),...()]

# Tuple of List  ---> ([],[],[])
# Tuple of Tuple  -----------------> ((),(),())
# ----------------// MD
# list []
# tuple ()

infra1 = ['Linux','bash','root','16Gb-RAM','i5']
infra2 = ['OL5','KSH','userA','8Gb-RAM','i3']
infra3 = ['OL6','TCSH','userB','8Gb-RAM','i7']
## Vs
infra = [ infra1,infra2,infra3] # List of List
print(infra)

print(infra[0])
print(infra[0][0])
print(infra[0][1])
print(infra[0][2])
print(infra[0][-1])

infra1 = ['Linux','bash','root','16Gb-RAM','i5']
infra2 = ['OL5','KSH','userA','8Gb-RAM','i3']
infra3 = ['OL6','TCSH','userB','8Gb-RAM','i7']

infra = [ infra1,infra2,infra3] # List of Listprin
print(infra)


# increase OL5 server 16Gb-RAM
# add 550GB SSD to OL6 server
# add new DEB15 Linux server details to an existing infra servers
# ex: ['DEB15','/bin/bash','admin','16Gb-RAM','i7','systemD']
# -----------------------------------------------------------
# using infra variable


infra[1][3] = '16Gb-RAM' # infra[1][-2] = '16Gb-RAM'
infra[2].append('550GB SSD')
infra.append(['DEB15','/bin/bash','admin','16Gb-RAM','i7','systemD'])

print(infra)

len(infra)


# List of tuple
#------------------
# [(),(),()]

infra1 = ('Linux','bash','root','16Gb-RAM','i5')
infra2 = ('OL5','KSH','userA','8Gb-RAM','i3')
infra3 = ('OL6','TCSH','userB','8Gb-RAM','i7')

infra = [infra1,infra2,infra3]
print(infra)

infra.append(('DEB15', '/bin/bash', 'admin', '16Gb-RAM', 'i7', 'systemD'))

print(infra)