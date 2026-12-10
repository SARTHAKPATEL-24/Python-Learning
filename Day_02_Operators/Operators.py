# OPERATORS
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

# LOGICAL OPERATORS 
a = True
b = False
print(a and b) #False
print(a or b)  #True
print(not a)   #False

x = 5
print(x > 0 and x < 10)  #True
print(x < 5 or x > 10)  #False
print(not(x > 3 and x < 10))  #False

#BITWISE OPERATORS
a = 10
b = 4

print(a & b) #0
print(a | b) #14
print(~a) #-11
print(a ^ b) #14
print(a >> b) #0
print(a << b) #160

a = 12  # Binary: 1100
b = 7   # Binary: 0111

# 1. Bitwise AND (&) - Only the 3rd bit from right is 1 in both
print("a & b =", a & b)    # 4  (Binary: 0100)
# 2. Bitwise OR (|) - All four positions have at least one 1
print("a | b =", a | b)    # 15 (Binary: 1111)
# 3. Bitwise XOR (^) - Differs in 1st, 2nd, and 4th positions
print("a ^ b =", a ^ b)    # 11 (Binary: 1011)
# 4. Bitwise NOT (~) - Flips all bits: -(12 + 1)
print("~a =", ~a)          # -13
# 5. Left Shift (<<) - Shifts bits of 12 left by 2 (12 * 2^2)
print("a << 2 =", a << 2)  # 48 (Binary: 110000)
# 6. Right Shift (>>) - Shifts bits of 7 right by 1 (7 // 2^1)
print("b >> 1 =", b >> 1)  # 3  (Binary: 0011)


#ASSIGNMENT OPERATORS
a = 10
b = a 
print(b) #10
b += a
print(b) #20
b -= a
print(b) #10
b *= a 
print(b) #100
b /= a
print(b) #10.0
b //= a
print(b) #1.0
b %= a
print(b) #1.0
b **= a
print(b) #1.0

x = 10
x += 5   #  x = 10 + 5
print("+= :", x)   # 15
x = 10
x -= 3   # x = 10 - 3
print("-= :", x)   # 7
x = 10
x *= 4   # x = 10 * 4
print("*= :", x)   # 40
x = 10
x /= 4   # x = 10 / 4
print("/= :", x)   # 2.5
x = 10
x //= 3  # x = 10 // 3
print("//=:", x)   # 3
x = 10
x %= 3   # x = 10 % 3 (10 divided by 3 leaves a remainder of 1)
print("%= :", x)   # 1
x = 10
x **= 3  # x = 10 ** 3 (10 to the power of 3)
print("**=:", x)   # 1000


#BITWISE ASSIGNMENT OPERATORS
a = 5        # Binary: 0101
a &= 3       # 0101 & 0011 = 0001
print(a)     # Output: 1
# 2. Bitwise OR Assignment (|=)
a = 5        # Binary: 0101
a |= 3       # 0101 | 0011 = 0111
print(a)     # Output: 7
# 3. Bitwise XOR Assignment (^=)
a = 5        # Binary: 0101
a ^= 3       # 0101 ^ 0011 = 0110
print(a)     # Output: 6
# 4. Bitwise Right Shift Assignment (>>=)
a = 8        # Binary: 1000
a >>= 2      # Shifts right by 2 -> 0010
print(a)     # Output: 2
# 5. Bitwise Left Shift Assignment (<<=)
a = 3        # Binary: 0011
a <<= 2      # Shifts left by 2 -> 1100
print(a)     # Output: 12


#TERNARY OPERATORS
a, b = 10, 20
min = a if a < b else b
print(min) #10

age = 20
status = "Adult" if age >= 18 else "Minor"
print(status)  # Output: Adult
