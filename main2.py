height=float(input("enter your height in cm: "))
weight=float(input("enter your weight in kg: "))

BMI= weight/(height/100)**2

print(f"your BMI is : {BMI}")
if BMI<=18.9:
    print("you are underweight")
elif BMI<=24.9:
    print("you are healthy")   
elif BMI<=29.9:
    print("you are overweight")
elif BMI<=34.9:
    print("you are obese")
else:
    print("you are over obese")            