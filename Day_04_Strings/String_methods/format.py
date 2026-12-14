# format(): formats string into a nicer output
first_name = 'Sarthak'
last_name = 'Patel'
age = 23
job = 'Student'
country = 'India'
sentence = 'I am {} {}. I am a {}. I am {} years old. I live in {}.'.format(first_name, last_name, job, age, country)
print(sentence) # I am Sarthak Patel. I am a Student. I am 23 years old. I live in India.

radius = 10
pi = 3.14
area = pi * radius ** 2
result = 'The area of a circle with radius {} is {}'.format(str(radius), str(area))
print(result) # The area of a circle with radius 10 is 314