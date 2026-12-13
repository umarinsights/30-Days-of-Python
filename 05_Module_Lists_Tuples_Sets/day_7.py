# Day 7 Sets Level 1 
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

len(it_companies) # 7
it_companies.add('Twitter')
it_companies.update(['Youtube','Netflix','HBO','Hulu'])
print(it_companies)
it_companies.pop()
#it_companies.remove('Sony') # Throws error
it_companies.discard('Sony') # Doesn't throw error

# Level 2
A.update(B)
print(A.intersection(B))
print(A.issubset(B))
print(A.isdisjoint(B))
A.update(B)
B.update(A)
print(A.symmetric_difference(B))
del A
del B

# Level 3
age_set = set(age)
print(len(age) - len(age_set))
# String is a series of characters, list is a series of different data types seperated via comma,
# tuple is similar to list except it is immutable and uses (), set is an unordered collection of items, but only holds unique items and uses {}.
string = 'I am a teacher and I love to inspire and teach people'
string_set = set(string.split(' '))
print(len(string_set)) # 10 words

