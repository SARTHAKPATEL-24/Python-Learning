# isalpha(): Checks if all string elements are alphabet characters (a-z and A-Z)
challenge = 'I am learning python'
print(challenge.isalpha()) # False, space is once again excluded
challenge = 'LearningPython'
print(challenge.isalpha()) # True
num = '123'
print(num.isalpha())      # False