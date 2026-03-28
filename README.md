# BMI Calculator (Python)

This is a simple BMI (Body Mass Index) Calculator built using Python as part of my learning journey.

##  Project Overview
This program takes user input (name, height, and weight), calculates BMI, and classifies it into categories such as underweight, normal weight, overweight, and obese.

## Features
- User input handling
- BMI calculation using formula
- Conditional logic (if/elif statements)
- Error handling for invalid inputs

## What I Learned
- Python fundamentals
- Working with user input
- Writing conditional statements
- Improving code structure and readability

##  How to Run
1. Download the file `bmi_calculator.py`
2. Open terminal or command prompt
3. Run the program:


## 💻 Code Preview

```python
name = input("Enter your name: ")
weight = float(input("Enter your weight in pounds: "))
height = float(input("Enter your height in inches: "))

bmi = (weight * 703) / (height ** 2)
print(f"Your BMI is: {bmi:.2f}")
