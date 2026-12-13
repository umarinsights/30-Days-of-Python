# Day 9 Exercise Level 1 
# age = int(input('Enter your age:'))
# if age >= 18:
#     print('You are old enough to drive.')
# else:
#     print('You need', 18-age, 'more years to drive.')

# my_age = 28
# your_age = int(input('Enter your age:'))
# if your_age > my_age:
#     print('You are ',your_age-my_age,'years older than me.')
# elif your_age == my_age:
#     print("We're twins")
# elif your_age > my_age and your_age-my_age == 1:
#     print('You are 1 year older than me.')
# else:
#     print("You're younger than me")

# a = int(input('Enter a number:'))
# b = int(input('Enter a number:'))
# if a > b :
#     print( a, "is greater than ",b)
# elif a < b :
#     print( a, "is less than ",b)
# else:
#     print( a, "is equal to ",b)

# Level 2 

# score = int(input('Enter your score:'))    
# grade = ''
# # TODO: your if / elif / else chain
# if score >= 80:
#     grade = 'A'
# elif score >= 70:
#     grade = 'B'
# elif score >= 60:
#     grade = 'C'
# elif score >= 50:
#     grade = 'D'
# elif score < 50:
#     grade = 'F'

# print(score, "->", grade)

month = int(input('Enter month:'))    
season = ''
# TODO: your if / elif / else chain
if month in ['September','October','November']:
    season = 'Autumn'
elif month in ['December','January','February']:
    season = 'Winter'
elif month >= 60:
    season = 'C'
elif month >= 50:
    season = 'D'
elif month < 50:
    season = 'F'