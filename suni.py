correct_pin = "1234"
max_attempts = 3

for attempt in range(max_attempts):
    entered_pin = input("Enter ATM PIN: ")

    if entered_pin == correct_pin:
        print("PIN accepted. Access granted.")
        break
    else:
        print("Incorrect PIN.")

else:
    print("Card blocked. Too many incorrect attempts.")correct_pin = "1234"
max_attempts = 3

for attempt in range(max_attempts):
    entered_pin = input("Enter ATM PIN: ")

    if entered_pin == correct_pin:
        print("PIN accepted. Access granted.")
        break
    else:
        print("Incorrect PIN.")

else:
    print("Card blocked. Too many incorrect attempts.")