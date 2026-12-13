import sys
from pathlib import Path

repo_root = Path(__file__).resolve().parents[1]
if str(repo_root) not in sys.path:
    sys.path.insert(0, str(repo_root))

from data.countries import countries

# List Exercises Level 1 
lst = []
lst = ['a','b','c','d','e','f','g']
print(len(lst))
print(lst[0],lst[-4],lst[-1])
mixed_data_types = ['umar',28,250,'married','tarauni']
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle','Amazon']
print(it_companies)
print(len(it_companies))
print(it_companies[0],it_companies[-4],it_companies[-1])
it_companies[0] = 'Meta'
print(it_companies)
it_companies.append('YouTube')
it_companies.insert(3,'Windows')
it_companies[0].upper()
print('#; '.join(it_companies))
print('Netflix' in it_companies)
it_companies.sort()
it_companies.sort(reverse=True)
print(it_companies[0:2])
print(it_companies[-3:])
print(it_companies[4])
it_companies.pop(0)
del it_companies[3:5]
it_companies.pop(-1)
it_companies.clear()
del it_companies
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']
full_stack = front_end + back_end
full_stack.insert(5,'Python')
full_stack.insert(6,'SQL')

#Level 2 
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
ages.sort()
print(ages[0],ages[-1])
print(ages)
print((ages[4]+ages[6])/2)
avg_age = sum(ages)/len(ages)
print(avg_age)
range = ages[-1] - ages[0]
print(range)
min_avg = ages[0] - avg_age
max_avg = ages[-1] - avg_age
difference = abs(min_avg - max_avg)
print(difference)
print(countries[96])
first_half = countries[0:97]
second_half = countries[97:]
full = first_half + second_half
print(len(full))
lst =['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']
first,second,third, *scandic = lst
print(scandic)


    

