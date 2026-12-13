# Day 8 Dictionaries Exercise 
dog = {'name': 'Daog', 'color':'Brown', 'breed': 'Shiba', 'legs': '4', 'age': 32}
student = {
    'first_name': 'Umar',
    'last_name': 'Waru',
    'gender': 'M',
    'marital_status': 'M',
    'skills': ['superhuman','strength', 'telepathy', 'superspeed'],
    'country': 'Nigeria',
    'city' : 'Kano',
    'address': 'undisclosed'
}
print(len(student)) #8
print(type(student['skills']))
student['skills'].append('teleportation')
student['skills'].append('healing factor')
print(student['skills'])
print(student.keys())
print(student.values())
student_tpl = student.items()
student.popitem()
del dog 
