time = int(input("Enter time (0–23): "))

if time < 12:
    print("Good Morning ")
elif time < 17:
    print("Good Afternoon ")
elif time < 21:
    print("Good Evening ")
else:
    print("Good Night ")
