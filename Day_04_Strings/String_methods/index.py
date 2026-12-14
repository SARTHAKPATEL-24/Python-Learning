# index(): Returns the lowest index of a substring, additional arguments indicate starting and ending index (default 0 and string length - 1). 
# If the substring is not found it raises a valueError.
challenge = 'I am learning python'
sub_string = 'arn'
print(challenge.index(sub_string))  # 7
print(challenge.index(sub_string, 9)) # error