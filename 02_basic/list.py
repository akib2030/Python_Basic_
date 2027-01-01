#store multiple items in a single variable
#one of 4(List, Tuple, Set, Dictionary) built-in data types, used to store collections of data
#ordered(if add a new item then it'll in the end), changeable(can add,remove) and allow duplicate values
#list DataType --> can any data type and can contain diffrent data type.It are defined as objects('list')

courses = ['Web', 'DBMS', 'AI', 'Math']

# print(courses)
# print(type(courses))
# print(len(courses))
# print(courses[-2])                # '-'index start from end
# print(courses[2:])                # index 0 to before 2(excluding),  {[2:]-->from index 2 to end}

courses.append('OOP')               #ordered
courses.insert(2,'DSA')            #insert in an index
# print(courses)

courses_1 = ['English', 'Bangla']
courses.extend(courses_1)           #a whole list insert into list
#print(courses)

courses.remove('English')          #pop
delete = courses.pop()             #alpabatically pop
# print(delete)                      #which pop the value
# print(courses)

courses.reverse()
#print(courses)
courses.sort(reverse=False)
#print(courses)
sorted(courses)                     #function, dont sort
#print(courses)

sort_courses = sorted(courses)
#print(sort_courses)                  #sort 

list = ['I', 2, 3, 'Me', True, 5, 7, 9, False]
#print(list)

num = [2, 4, 1, 0, -6, 8, 3]
# print(sum(num))
# print(num.index(8))                  #find the index number
# print(1 in num)

#courses = ['AI', 'DBMS', 'DSA', 'Math', 'OOP', 'Web']
for item in courses:
    print(item)
for index, item in enumerate(courses, start=1):  
    print(index, item)

#courses = ['AI', 'DBMS', 'DSA', 'Math', 'OOP', 'Web']
courses_str = ', '.join(courses)
print(courses_str)

new_list = courses_str.split(' - ')
print(new_list)

empty_list = []              #or, empty_list = list()
print(empty_list)
