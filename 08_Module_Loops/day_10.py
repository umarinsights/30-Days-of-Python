# Day 10 Exercises Level 1
# for num in range(0,11):
#     print(num)

# digit = 0 
# while digit < 11:
#     print(digit)
#     digit +=1


hash='#'
# for i in range(0,8):
#     print(hash)
#     hash+='#'


# for i in range(8):
#     for j in range(8):
#         print(hash,end=' ')
#     print()

# num = 0
# while num <= 10:
#     print(num,'x',num,'=',num*num)
#     num += 1 

# lst = ['Python', 'Numpy','Pandas','Django', 'Flask']
# for name in lst:
#     print(name)

# for i in range(0,100):
#     if i % 2 == 0:
#         print(i)

# for i in range(0,100):
#     if i % 2 != 0:
#         print(i)

# Level 2
all = list(range(0,101))
total = 0
total_even = 0
total_odd = 0
# for i in all:
#     total += i
#     print('The sum of all numbers is',total)

for i in all:
    if i % 2 == 0:
        total_even += i 
    elif i % 2 != 0:
        total_odd += i
    print('The sum of all evens is',total_even,'. And the sum of all is',total_odd)

# Level 3 
