# Task
# ----
# Write a python program use while loop
#  - initialize a pin Number (ex: pin = 1234)
#  - read a pin Number from <STDIN>
#  - test with input pin and existing pin ->Break ->Success
#
#  - if a 3 attempts are failed - pin is blocked
# ---------------------------

pin = 1234
attempts = 0

while attempts < 3:
    entered_pin = input("Enter PIN: ")

    if entered_pin == str(pin):
        print("Success")
        break

    attempts += 1
    print("Incorrect PIN")

if attempts == 3:
    print("PIN is blocked")
