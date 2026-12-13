# wap
# read a login name in <STDIN>
# test - input login user is root <or> admin
# read a port number and initialize app details
# previus code
# display message your not admin if login user is not root or admin

login_name = input("Enter login name: ").strip()

if login_name.lower() in ("root", "admin"):
    port_number = int(input("Enter port number: "))
    app_details = {"login_name": login_name, "port_number": port_number}
    print("App details initialized:", app_details)
else:
    print("You are not admin")