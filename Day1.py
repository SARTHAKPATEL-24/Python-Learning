# VARIABLE AND TYPE
name = "Sarthak"  # string (Sarthak) (text)
age = 23    # int (23)  (whole number)
height = 5.9  # float (decimal)
is_student = True  # boolean (True/Flase)

print(name, age)  # Sarthak 23
print(type(age))  # <Class 'int'> 


# f-STRING 
print(f"{name} is {age} years old") # Sarthak is 23 years old
print(f"Next year: {age + 1}")  # Next year: 24


# INPUT AND OPERATORS
x = int(input("Enter a number: "))  # 8
print(x + 3, x - 2, x * 3, x ** 2)  # 11 6 24 64
print(10/3, 10//3, 10%3)  # 3.3333333333333335, 3(floor division), 1(remainder)


num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))
result = num1 + num2
print("Addition: ", result)

# ARITHMETIC OPERATORS
a = 10
b = 3
print(a + b)  # 13
print(a - b)  # 7
print(a * b)  # 30
print(a / b)  # 3.3333333333333335
print(a // b) # 3
print(a % b)  # 1
print(a ** b) # 1000

# RELATIONAL OPERATORS
a = 20
b = 10
print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)



