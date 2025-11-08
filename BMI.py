weight = float(input("Enter Your weignt in KG "))
height = float(input("Enter Your weignt in m "))

bmi = (weight) / (height **2)
print("Bmi is ",bmi)
if bmi<18.5:
    print("Your under weight")

elif bmi<25.5:
    print("Your normal")

elif bmi<29.9:
    print("Your over weight")

elif bmi<34.9:
    print("Your obese")

else:
    print("Your exteremly obese") 