# isidentifier(): Checks for a valid identifier - it checks if a string is a valid variable name
challenge = '24LearningPython'
print(challenge.isidentifier()) # False, because it starts with a number
challenge = 'i_dam_learning_python'
print(challenge.isidentifier()) # True