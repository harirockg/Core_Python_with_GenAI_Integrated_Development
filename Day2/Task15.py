log1 = ['systemd','init','apache2','httpd']
log2 = ['init','apache2','prometheus','winutils']

set(log1) # typecast to set
set(log2) # typecast to set

# union            |    <or>  union()
# intersection     &     <or> intersection()
# difference       -     <or>  difference()
# symmetric_difference   ^  <or> symmetric_difference()

S1 = set(log1) # typecast to set
S2 = set(log2) # typecast to set

print(S1|S2) # union

print(S2|S1)

print(S1.union(S2))
# <or>
print(S2.union(S1))

print(S1.union(S2))
# <or>
print(S2.union(S1))

print(S1.symmetric_difference(S2))
# <or>
print(S2.symmetric_difference(S1))

print(S1.difference(S2))
# <or>
print(S1-S2)


print(S2.difference(S1))
# <or>
print(S2-S1)


