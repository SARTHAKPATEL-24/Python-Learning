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
