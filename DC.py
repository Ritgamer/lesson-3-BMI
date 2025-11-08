Age = int(input("Enter your Age "))
if Age<=0:
    print("Its invalid")

else:
    if Age%2 == 0:
        print("your age is even")
    else:
        print("your age is odd")