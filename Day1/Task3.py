# task
# write a python program:
# read a shell name from <STDIN>
# test input shell name is bash - initialize shell profile details
#         |->initialize config filename /etc/bashrc
# test input shell name is ksh - initialize shell profile file /etc/kshrc
# test input shell name is csh - initialize shell profile file /etc/cshrc
# |
# default shell name is /bin/nologin  profile file /etc/profile
#display - shell name and profile name

shell_name = input('enter shell name: ')

if shell_name == "bash":
    profile = "/etc/bashrc"
elif shell_name == "ksh":
    profile = "/etc/kshrc"
elif shell_name == "csh":
    profile = "/etc/cshrc"
else:
    shell_name = "/bin/nologin"
    profile = "/etc/profile"

print("Shell name:", shell_name)
print("Profile name:", profile)
# print(f'Shell name is:{shell_name} and profile filename:{profile}')
