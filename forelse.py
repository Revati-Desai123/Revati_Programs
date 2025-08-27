password = False
for number in range(3):
    print("Password", number + 1)
    if password:
        print("Access Granted")
        break

else:
    print("Access Denied")