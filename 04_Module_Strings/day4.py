string = 'Thirty', 'Days', 'Of', 'Python' 
print(' '.join(string)) # 1.
string = 'Coding', 'For' , 'All' 
print(' '.join(string)) # 2.
company = 'Coding For All' # 3.
print(company) # 4.
print(len(company)) # 5.
print(company.upper()) # 6.
print(company.lower()) # 7.
print(company.capitalize(),company.title(),company.swapcase()) # 8.
print(company[7:]) # 9.
print(company.index('Coding')) # 10.
print(company.replace('Coding','Python')) # 11. Skipped 12, incorrect reference
print(company.split(' ')) # 13.
faang = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
print(faang.split(',')) # 14.
print(company[0]) # 15.
print(company[-1])# 16.
print(company[10])# 17.
quote = 'Python For Everyone'
abbrev1 = 'PFE' #18.
quote = 'Coding For All'
abbrev2 = 'CFA' #19.
print(abbrev1)
print(company.index('C')) # 20.
print(company.index('F')) # 21.
# print(company.rfind('l')) # 22.
sentence = 'You cannot end a sentence with because because because is a conjunction'
print(sentence.find('because')) #23.
print(sentence.rindex('because')) #24.
print(sentence[31:54]) #25.
print(sentence.find('because')) #26.
print(sentence[31:54]) #27.
print(company.startswith('Coding')) #28.
print(company.endswith('Coding')) #29.
string = '  Coding For All '
print(string.strip('  ')) # 30.

var1 = '30DaysOfPython' #false
var2 = 'thirty_days_of_python' #true
print(var1.isidentifier(),var2.isidentifier()) #31.

libraries = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print('# '.join(libraries)) #32.

print('I am enjoying this challenge.\nI just wonder what is next.') #33.
print('Name\tAge\tCountry\tCity\t\nAsabeneh 250\tFinland\tHelsinki') #34

radius = 10
pi = 3.14
exp = 2
area = pi * 10 **2
print('radius = {}'.format(radius))
print('area = {} * radius ** {}'.format(pi,exp))
print('The area of a circle with radius {} is {} meters square.'.format(radius,int(area))) #35

a = 8
b = 6
print('{} + {} = {}'.format(a,b,a+b))
print('{} - {} = {}'.format(a,b,a-b))
print('{} * {} = {}'.format(a,b,a*b))
print('{} / {} = {}'.format(a,b,a/b))
print('{} % {} = {}'.format(a,b,a%b))
print('{} // {} = {}'.format(a,b,a//b))
print('{} ** {} = {}'.format(a,b,a**b))


















