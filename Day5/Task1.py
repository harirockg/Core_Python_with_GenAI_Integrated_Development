# file name starts with test
# unittest -> class name starts with test_<...>:
# pytest  ---> function name starts with test..
assert 10 == 10


port = 5000
assert port >3000


assert port < 3000


# pip install pytest
# python -m pytest test_code1.py {enter}
# python -m pytest {enter} <==

# file: app.py                    file: test_app.py
# ----------------                ---------------------
#                                 import pytest
#                                 import app
# def get_operation(url):         def test_demo1():
#       ....                              ... app.get_operation()
# ---------------------
#

# import <module>
# <module>.Member
#             |->variable,function,class...

# <or>
# from <module> import Member(s)
# |->python keyword

import os
print(os.getcwd())


from os import getcwd
print(getcwd())