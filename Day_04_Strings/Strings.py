# Strings

# single line string
# Strings can be created using either single ('...') or double ("...") quotes.
letter = 'S' # A string could be a single character or a bunch of texts
print(letter) # S
print(len(letter)) # 1

greeting = "Hello_World" # String could be  a single or double quote,"Hello_World!"
print(greeting) # Hello_world
print(len(greeting)) # 11

sentence = "I am enjoying python"
print(sentence) # I am enjoying python

# Multiline String
# Use triple quotes ('''...''' ) or ( """...""") for strings that span multiple lines. Newlines are preserved.
# ('''...''')
multiline_string = '''I am a student and enjoy learning.
Right now i am learning Python language to grow my career
in AI/ML side.'''
print(multiline_string)
# (""".....""")
multiline_string = """I am a student and enjoy learning.
Right now i am learning Python language to grow my career
in AI/ML side."""
print(multiline_string)

# String Concatenation
first_name = 'Sarthak'
last_name = 'Patel'
space = ' '
full_name = first_name + space + last_name
print(full_name) # Sarthak Patel
# Checking length of a string using len() builtin function
print(len(first_name)) # 7
print(len(last_name)) # 5
print(len(first_name) > len(last_name)) # True
print(len(full_name)) # 13

# Unpacking characters
language = 'Python'
a, b, c, d, e, f = language
print(a) # P
print(b) # y
print(c) # t
print(d) # h
print(e) # o
print(f) # n
print(a,b,c,d,e,f) # P y t h o n

# Accessing characters in strings by index
language = 'Python'
first_letter = language[0]
print(first_letter) # P
second_letter = language[1]
print(second_letter) # y
last_index = len(language) - 1
last_letter = language[last_index]
print(last_letter) # n

# If we want to start from right end we can use negative indexing. -1 is the last index
language = 'Python'
last_letter = language[-1]
print(last_letter) # n
second_last = language[-2]
print(second_last) # o

# Slicing
language = 'Python'
# starts at zero index and up to 3 but not include 3
first_three = language[0 : 3]
print(first_three) # Pyt
last_three = language[3 : 6]
print(last_three) # hon
# Another way
last_three = language[-3:]
print(last_three) # hon
last_three = language[3:]
print(last_three) # hon

# Reversing a String
greeting = 'Hello, World!'
print(greeting[::-1]) # !dlroW ,olleH

# Skipping Characters While Slicing
language = 'Python'
pto = language[0:6:2] #
print(pto) # Pto