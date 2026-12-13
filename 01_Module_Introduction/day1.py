# Day 1 - 30DaysOfPython Challenge
from math import sqrt


print(6 + 2)  
print(6 - 2)   
print(7 * 2)   
print(6 / 2)   
print(5 ** 2)  
print(8 % 2)   
print(6 // 2)  

# Checking data types

print(type(10))                  
print(type(3.14))                
print(type(1 + 3j))              
print(type('Umar'))         
print(type([1, 2, 3]))          
print(type({'name':'Umar'})) 
print(type({9.8, 3.14, 2.7}))    
print(type((9.8, 3.14, 2.7)))    
print(type(3 == 3))             
print(type(3 >= 3))      

print(456) # Integer
print(32.5) # Float
print(4j) # Complex
print('Habits') # String
print(2==2) # Boolean
print([23,43,12,'consistency','habits','practice',True]) # List
print(('Umar','Aminu','Abdu','Huda','Rabia')) # Tuple
print({2,4,6,8}) # Set
print({'name':'Umar','age':28,'height':500}) # Dictionary

# Finding an Euclidian distance between two points p1 and p2
p1 = (2,3)
p2 = (10,8)
euclidian_distance = sqrt(((10-2) ** 2) + ((8-3) ** 2))
print(euclidian_distance)