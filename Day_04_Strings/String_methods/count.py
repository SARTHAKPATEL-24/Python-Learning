# 2. count(): returns occurrences of substring in string, count(substring, start=.., end=..). 
# The start is a starting indexing for counting and end is the last index to count.
challenge = 'I am learning python'
print(challenge.count('y')) # 1
print(challenge.count('y', 7, 14)) # 0 
print(challenge.count('th')) # 1