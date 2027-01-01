#Integers & Floats
#Run  --> python3 02_dataType.py

num = 3.3444444
print(num)
print(type(num))


#===== Arithmetic Operations ======
#'+', '-', '*', '/', '//'(floor division), '**'(exponent), '%'
print(3//2)   #1
print(3 * (2+3))           #15

value = 2
value *=10
print(value)                 #20
print(abs(-0.3))            #0.3
print(round(3.85, 1))       #3.9


#===== Comparisons ========
#'==',  '!='(not equal),  '>',  '<',  '>=',  '<='
num1 = '3'
num2 = '2'

print(num1 < num2)            #false
print(num1 + num2)            #32  [concatenate]

num1 = int(num1)             #type cast
num2 = int(num2)
print(num2 + num1)            #5