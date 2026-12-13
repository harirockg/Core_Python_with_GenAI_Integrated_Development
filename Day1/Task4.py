# Looping statements
# --------------------
# |->Code block - block will execute more than one time
# 1. Conditional style loop - while
#    ------------------
#       test the condition ->True ->Code block will execute
#                          |_False ->Won't execute
#
# 2. Collection style loop - for

i = 0
while i < 5:
    print(f'i value:{i}')
    i = i+1
while False:
    print('Hello')

# break - exit from loop
# continue - ignore the current iteration - move to the next step
# --------
