# task 1
# wap
# read a port no fron <STDIN>
#test input port number =range is 5001-5999
# intialize app name is crm
# intialize app name is demoApp
# display app name and running port number to monitor

app_name_1 = "crm"
app_name_2 = "demoApp"

port_input = input("Enter port number: ")

if port_input.isdigit():
    port = int(port_input)
    if 5001 <= port <= 5999:
        print(app_name_1, "running on port", port)
        print(app_name_2, "running on port", port)
    else:
        print("Port number must be between 5001 and 5999")
else:
    print("Invalid port number")