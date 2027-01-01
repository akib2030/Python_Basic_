#String

message = """Im eco
from chattogram 
live in Dhaka"""
#message = "Amer's sister"      # in single cot(' ') --> 'Amer\'s sister'
message = message.replace('Dhaka', 'KSA')

print(message)
print(len(message))        #38
print(message[20:])       #_:_ --> index 1st '_' starting to 2nd '_' the end
print(message.lower())
print(message.upper())
print(message.count('c'))    #count --> how many times 
print(message.find('in'))     #find the index number, if doesn't exist then --> -1



#*************  concatenate   ****************
greeting = 'Hello'  
name = 'Abtahi'

# greeting = greeting + ', ' + name + ' welcome!'
#greeting = '{} {}. Welcome!'.format(greeting, name)
greeting = f'{greeting}, {name.upper()}. Welcome!'      #f string
print(greeting)

#print(dir(name))
#print(help(str))
