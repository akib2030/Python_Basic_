#ordered, unchangeable and Allows duplicate members
num =(4, 2, 4, 5, 1, 8)
print(num)

for item in num:
    print(item)

values= ('Akib', 3, True, 2.45, 'Dhaka', False)
for index, item in enumerate(values, start=1):
    print(index, item)

#Mutable --> can change the value of an item
list_1 = ['History', 'Math', 'Web', 'Physics']
list_2 = list_1
print(list_1)
print(list_2)

list_1[0] = 'DBMS'
print(list_1)
print(list_2)

#Immutable --> cannot change the value of an item
tuple_1 = ('History', 'Math', 'Web', 'Physics')
tuple_2 = tuple_1
print(tuple_1)
print(tuple_2)

#tuple_1[0] = 'DBMS'           #unchangeable
print(tuple_1)
print(tuple_2)

empty_tuple = ()  #or empty_tuple = tuple()
print(empty_tuple)