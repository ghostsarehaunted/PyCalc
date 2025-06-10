# Fork of PyOS V2.4.1 PyCalc
import math
print(f"Welcome to PyCalc!")
print("Select one of the following operations:")
print("[1] - Addition")
print("[2] - Subtraction")
print("[3] - Multiplication")
print("[4] - Division")
print("[5] - Exponent")
print("[6] - Hypotenuse (Pythagorean Theorem)")
print("[7] - Circumfrence of a circle")
user_select_pycalc = input("Select 1,2,3,4,5,6 or 7: ")
if user_select_pycalc == "1":
    add_first = int(input("Enter your first number: "))
    add_second = int(input("Enter a second number: "))
    add_total = add_first + add_second
    print(f"Your total value is {add_total}.")
if user_select_pycalc == "2":
    sub_first = int(input("Enter your first number: "))
    sub_second = int(input("Enter a second number: "))
    sub_total = sub_first - sub_second
    print(f"Your total is {sub_total}.")
if user_select_pycalc == "3":
    multi_first = int(input("Enter your first number: "))
    multi_second = int(input("Enter a second number: "))
    multi_total = multi_first * multi_second
    print(f"Your total is {multi_total}.")
if user_select_pycalc == "4":
    div_first = int(input("Enter your first number: "))
    div_second = int(input("Enter a second number: "))
    div_total = div_first / div_second
    print(f"Your total is {div_total}.")
if user_select_pycalc == "5":
    exp_first = float(input("Enter the base number: "))
    exp_second = float(input("Enter the power you want to go by: "))
    exp_total = exp_first ** exp_second
    print(f"Your total is {exp_total}")
if user_select_pycalc == "6":
    a = float(input("Enter side A: "))
    b = float(input("Enter side B: "))
    c = math.sqrt(pow(a, 2) + pow(b, 2))
    print(f"The hypotenuse of your triangle is {c}")
if user_select_pycalc == "7":
    radius = float(input("Enter the radius of the circle: "))
    circumference = 2 * math.pi * radius
    rounded_circumference = round(circumference, 3)
    print(f"The circumference is {rounded_circumference}")
