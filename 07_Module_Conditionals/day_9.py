# Day 9 Exercise Level 1 
age = int(input('Enter your age:'))
if age >= 18:
    print('You are old enough to drive.')
else:
    print('You need', 18-age, 'more years to drive.')

my_age = 28
your_age = int(input('Enter your age:'))
if your_age > my_age:
    print('You are ',your_age-my_age,'years older than me.')
elif your_age == my_age:
    print("We're twins")
elif your_age > my_age and your_age-my_age == 1:
    print('You are 1 year older than me.')
else:
    print("You're younger than me")

a = int(input('Enter a number:'))
b = int(input('Enter a number:'))
if a > b :
    print( a, "is greater than ",b)
elif a < b :
    print( a, "is less than ",b)
else:
    print( a, "is equal to ",b)

# Level 2 

score = int(input('Enter your score:'))    
grade = ''
# TODO: your if / elif / else chain
if score >= 80:
    grade = 'A'
elif score >= 70:
    grade = 'B'
elif score >= 60:
    grade = 'C'
elif score >= 50:
    grade = 'D'
elif score < 50:
    grade = 'F'

print(score, "->", grade)

month = input('Enter month:')  
season = ''

if month in ['September','October','November']:
    season = 'Autumn'
elif month in ['December','January','February']:
    season = 'Winter'
elif month in ['March','April','May']:
    season = 'Spring'
elif month in ['June','July','August']:
    season = 'Summer' 
print('Season is',season)

fruits = ['banana', 'orange', 'mango', 'lemon']
fruit = input('Enter fruit:')
if fruit not in fruits:
    fruits.append(fruit)
    print(fruits)
elif fruit in fruits:
    print('That fruit already exist in the list')

# Level 3

person = {
    'first_name': 'Asabeneh ',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
    }
person['full_name'] = person['first_name'] + person['last_name']

if 'skills' in person:
    print(person['skills'][2])
if 'skills' in person and 'Python' in person['skills']:
    print(person['skills'][4])
if 'skills' in person:
    if 'skills' == ['JavaScript','React']:
        print('He is a front end developer')
    elif 'skills' == ['Node','Python','MongoDB']:
        print('He is a backend developer')
    elif 'skills' == ['React','Node','MongoDB']:
        print('He is a fullstack developer')
    else:
        print('Unknown title')
if person['is_married'] == True and person['country'] == 'Finland':
    print(person['full_name'],'lives in',person['country'],'. He is married.')