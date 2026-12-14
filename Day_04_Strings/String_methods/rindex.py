# rindex(): Returns the highest index of a substring, additional arguments indicate starting and ending index (default 0 and string length - 1)
challenge = 'I am learning python'
sub_string = 'ni'
print(challenge.rindex(sub_string))  # 9
print(challenge.rindex(sub_string, 12)) # error
print(challenge.rindex('on', 8)) # 18