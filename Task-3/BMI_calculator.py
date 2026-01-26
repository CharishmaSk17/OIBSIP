weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

BMI = weight / (height ** 2)

print("Your BMI is:", round(bmi, 2))

if BMI < 18.5:
    print("Category: Underweight")
elif BMI < 25:
    print("Category: Normal weight")
elif BMI < 30:
    print("Category: Overweight")
else:
    print("Category: Obese")