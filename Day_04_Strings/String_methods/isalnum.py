# isalnum(): Checks alphanumeric character
challenge = 'LearningPython'
print(challenge.isalnum()) # True

challenge = '30DaysPython'
print(challenge.isalnum()) # True

challenge = 'I am learning python'
print(challenge.isalnum()) # False, space is not an alphanumeric character

challenge = 'I am learning python 2026'
print(challenge.isalnum()) # False