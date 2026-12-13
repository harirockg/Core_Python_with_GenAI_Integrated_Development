# import <module>
# config_Files = <module>.fx()
config_Files = ('/etc/f1','/etc/f2','/etc/f3','/etc/f4')
#
# delete 1st index
# append new config C:\\win32\\f1.cfg
# modify 0th index /etc/hosts
#

# config_Files = ('/etc/f1','/etc/f2','/etc/f3','/etc/f4')

# tv = list(config_Files) # typecast to list
# removed_file = tv.pop(1)
# tv.append('C:\\win32\\f1.cfg')
# tv[1] = '/etc/hosts'

# config_Files = tuple(tv) # typecast to tuple
# print(config_Files)


# 1. Convert tuple to a mutable list
temp_list = list(config_Files)

# 2. Delete 1st index ('/etc/f2')
del temp_list[1]  # or temp_list.pop(1)

# 3. Append new config
temp_list.append(r'C:\win32\f1.cfg')  # raw string r'' avoids backslash escaping issues

# 4. Modify 0th index
temp_list[0] = '/etc/hosts'

# 5. Convert back to a tuple
config_Files = tuple(temp_list)

print(config_Files)
# Output: ('/etc/hosts', '/etc/f3', '/etc/f4', 'C:\\win32\\f1.cfg')