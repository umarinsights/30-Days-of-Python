#Day2: 30 days of python programming

first_name = 'Umar'
last_name = 'Waru'
full_name = first_name + ' ' + last_name
country = 'Nigeria'
city = 'Kano'
age = 360
year = 2026
is_married = True
is_true = True
is_light_on = True
first_name,last_name,country,is_married = 'Umar','Waru','Nigeria',True


print(type(first_name))          
print(type(last_name))                  
print(type(full_name))                
print(type(country))              
print(type(city))                
print(type(age))        
print(type(year)) 
print(type(is_married))               
print(type(is_true))
print(type(is_light_on))
print(len(first_name))
print(len(first_name) - len(last_name))

num_one,num_two = 5, 4
total = num_one + num_two
diff = num_one - num_two
product = num_one * num_two
division = num_one / num_two
remainder = num_one % num_two
exp = num_one ** num_two
floor_division = num_one // num_two

radius = 30
area_of_circle = 3.14 * radius ** 2
circum_of_circle = 2 * 3.14 * radius
radius = int(input("Enter radius: "))
area_of_circle = 3.14 * radius ** 2


first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
country = input("Enter your country: ")
age = input("Enter your age: ")
print(first_name,last_name,country,age)
