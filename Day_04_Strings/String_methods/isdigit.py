# isdigit(): Checks if all characters in a string are numbers (0-9 and some other unicode characters for numbers)
challenge = 'Learning'
print(challenge.isdigit()) # False
challenge = '24'
print(challenge.isdigit())   # True
challenge = '\u00B2'
print(challenge.isdigit())   # True