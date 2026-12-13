import time

correct_pin = "1234"
max_attempts = 3
attempts = 0

with open("pin_history.log", "a") as log_file:
    while attempts < max_attempts:
        entered_pin = input("Enter your 4-digit ATM PIN: ")
        attempts += 1
        timestamp = time.ctime()

        if entered_pin == correct_pin:
            print("PIN verified. Access granted!")
            log_file.write(f"[{timestamp}] Attempt {attempts}: validpin (Entered: {entered_pin})\n")
            break
        else:
            remaining = max_attempts - attempts
            log_file.write(f"[{timestamp}] Attempt {attempts}: invalidpin (Entered: {entered_pin})\n")
            if remaining > 0:
                print(f"Invalid PIN. {remaining} attempt(s) remaining.")
    else:
        timestamp = time.ctime()
        print("Maximum attempts exceeded. Your PIN is blocked.")
        log_file.write(f"[{timestamp}] Status: pinblocked after {max_attempts} failed attempts\n")