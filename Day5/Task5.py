# project/
#    |-----> m1.py m2.py ... m100.py
#    |-----> Dir1/
#                |__ m111.py m112.py m113.py
#                |__ Sub1/
#                      |___ m120.py
# ...
# --------------- //To run this project - import all 120 files

# file: ab.py               file: p1.py
# -------------            -------------
# app = 'flask'             import ab               import project
# port = 3000                      |--->module              |-->module
#                           var = 120
#                           print(var)
#                           print(ab.app) # Vs print(app) ->Error
# ---------------------
# __main__.app | flask       __main__.var | 120
# -------------|----------    ---------------------
# __main__.port| 3000           ab.app   | flask
# -------------------------   ----------------------
# package - structure
# ----------------------

# step 1:  create a project Folder/Directory
# step 2:  collect all the .py files under project Folder/Directory
# step 3:  create a package initialization file __init__.py
# step 4:  copy all the external symbols to __init__.py file
#              from Dir1.Dir2.Dir3.filename import *
# step 5:  test your package -> import Folder/Directory
#                               Folder.member





