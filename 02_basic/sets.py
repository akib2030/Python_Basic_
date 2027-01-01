#unordered, unchangeable*, and unindexed. No duplicate members

mySet = {'Akib', 'Hosen', 'Chowdhury', 'Abtahi'}
print(mySet)                        #unordered

for index, item in enumerate(mySet, start=1):
    print(index, item)

mySet.add('Akib')
print(mySet)                               #doesnt allow duplicate

#mySet[0] = 'Atahadi'                      #doesnt support indexing, unchangeable
print('Abtahi' in mySet)                   #true

person = {'Rakib', 'Akib', 'Amer', 'Eman', 'Chowdhury'}
print(mySet.intersection(person))

#empty_set = {}                                 #it's dectionary
empty_set = set()
print(empty_set)
