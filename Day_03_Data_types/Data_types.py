# DATA TYPES

# Integers Data Type
a = 12
b = 4
print(a, b)  # 12 4
c = 5000000000000000000000 #we can store long integer
print(c)
d = 1e309  # It will show inf in o/p so last limit is 1e308
print(d) 


# Float Data Type
price = 19.99
temperature = -4.5
whole_float = 5.0
print(price, temperature, whole_float)

large_num = 1.5e4   # 15000.0 (1.5 × 10^4)
small_num = 2.5e-3  # 0.0025  (2.5 × 10^-3)
max_num = 1.e309
print(max_num) # It will show inf so last limit in float is 1.e308


# Complex Data Type
# Using literal notation (a + bj)
z1 = 3 + 4j
z2 = -2.5 - 1.5j
z3 = 5j              
z4 = complex(3, 4)   # Output: (3+4j)
z5 = complex(6)      # Output: (6+0j)
print(type(z1))      # Output: <class 'complex'>


# Boolean Data Type
is_active = True
has_permission = False
print(is_active)
print(has_permission)
print(type(is_active))  # Output: <class 'bool'>


# String Data Type
# Single and double quotes (functionally identical)
greeting = 'Hello, World!'
language = "Python"
print(greeting)
print(language)
# Multi-line string using triple quotes
paragraph = """This is line one.
This is line two."""
print(paragraph)
# Numbers inside quotes are treated as strings, not numbers
zip_code = "380001"
print(zip_code)
print(type(zip_code))  # Output: <class 'str'>


# List Data Type
a = [1, 2, 3]
print(a)
b = ["Python", "For", "AI", 4, 5]
print(b[3])
print(b[-3])

integers = [10, 20, 30, 40]
floats = [3.14, 9.81, 2.71]
strings = ["apple", "banana", "cherry"]
booleans = [True, False, True]
print(integers, floats, strings, booleans)
# Heterogeneous list (mixed data types)
mixed_list = [42, "Python", 3.14, True, None]
print(mixed_list)
# Nested list (a list containing other lists, dictionaries, or tuples)
nested_list = [
    [1, 2, 3],
    ("tuple_item", 99),
    {"key": "value"}
]
print(nested_list)


# Set Data Type
s1 = {"a", "a", "b", "c", "b"}
print(s1)

# Creating sets with curly braces or set()
fruits = {"apple", "banana", "cherry", "apple"}
print(fruits)  # Output: {'apple', 'banana', 'cherry'}
# Empty set (Note: {} creates an empty dictionary, not a set)
empty_set = set()
print(empty_set)
# Mixed immutable data types (strings, numbers, tuples)
mixed_set = {"Python", 42, 3.14, (1, 2)}
print(mixed_set)
# Adding and removing items
fruits.add("orange")
fruits.remove("banana")
print(fruits)


# Tuple Data Type
t1 = (1,)
print(type(t1))
t2 = ('Python', 'For', 'AI/ML', 1, 2)
print(t2[3])
print(t2[-3])

# Empty tuple
empty_tup = ()
# Homogeneous data types (all integers or all strings)
numbers = (10, 20, 30)
fruits = ("apple", "banana", "cherry")
# Mixed (heterogeneous) data types
mixed_tup = (42, "Python", 3.14, True)
print(mixed_tup)
# Single-element tuple (trailing comma is mandatory)
single_tup = ("hello",)  # type: tuple
not_a_tuple = ("hello")  # type: str
print(single_tup, not_a_tuple)
# Tuple packing (parentheses are optional)
packed_tup = 1, "two", 3.0
print(packed_tup)
# Using the tuple() constructor
from_list = tuple([1, 2, 3])  # Output: (1, 2, 3)
print(from_list)


# Dictionary Data Type
valid_keys = {
    "name": "Aarav",          # String key
    101: "Room Number",       # Integer key
    3.14: "Pi",               # Float key
    True: "Active Status",    # Boolean key
    (10, 20): "Coordinates"   # Tuple key
}

mixed_values = {
    "username": "coder_99",                 # String
    "age": 25,                              # Integer
    "rating": 4.8,                          # Float
    "is_verified": True,                    # Boolean
    "middle_name": None,                    # NoneType
    "skills": ["Python", "SQL", "Git"],     # List
    "rgb_color": (255, 0, 128),             # Tuple
    "unique_ids": {101, 102, 103},          # Set
    "address": {                            # Nested Dictionary
        "city": "Ahmedabad",
        "zip": 380001
    }
}
