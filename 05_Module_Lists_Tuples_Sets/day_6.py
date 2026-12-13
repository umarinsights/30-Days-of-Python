# Day 6 Tuple Exercise Level 1 
empty_tpl = tuple()
brothers = ('Bob','Rob','Steve')
sisters = ('Jill','Barbara','Jane')
siblings = brothers+sisters
len(siblings) # 6 
parents = ('Ma','Pa')
family_members = parents+siblings

# Level 2
parents, siblings = family_members[:2], family_members[2:]
fruits = ('Apple','Orange','Tomato')
vegetables = ('Broccoli','Cabbage','Lettuce')
animal_prod = ('Milk','Cheese','Eggs')
food_stuff_tp = fruits + vegetables + animal_prod
food_stuff_lt = list(food_stuff_tp)
print(food_stuff_lt[-5])
print(food_stuff_lt[0:3],food_stuff_lt[-3:])
del food_stuff_tp
nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
print('Estonia' in nordic_countries)
print('Iceland' in nordic_countries)