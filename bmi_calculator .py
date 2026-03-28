# Simple BMI Calculator
# Created as part of my Python learning journey

name = input("Enter your name: ")

try:
    weight = float(input("Enter your weight in pounds: "))
    height = float(input("Enter your height in inches: "))

    if weight <= 0 or height <= 0:
        print("Please enter valid positive values.")
    else:
        bmi = (weight * 703) / (height ** 2)
        print(f"\nYour BMI is: {bmi:.2f}")

        if bmi < 18.5:
            print(f"{name}, you are underweight.")
        elif bmi <= 24.9:
            print(f"{name}, you are normal weight.")
        elif bmi <= 29.9:
            print(f"{name}, you are overweight.")
        elif bmi <= 34.9:
            print(f"{name}, you are obese.")
        elif bmi <= 39.9:
            print(f"{name}, you are severely obese.")
        else:
            print(f"{name}, you are morbidly obese.")

except ValueError:
    print("Please enter valid numeric values.")