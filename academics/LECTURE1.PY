# print("hello world")
# print("pratyush")
# print("hello world ","pratyush")
# print(23)
# print(23+35)

# # VARIABLES

# name = "bhsodii"
age = 69
# price =69.69

# print(name)
# # to print variables dont use""
# print("name") 
# print("my name is :", name)
# print("my age is :", age)

age2  = age
# print(age2)


# # 1. Identifiers can be combination of uppercase and lowercase letters, digits or an underscore(_). So myVariable, variable_1, variable_for_print all are valid python identifiers.
# # 2. An Identifier can not start with digit. So while variable1 is valid, 1variable is not valid.
# # 3. We can’t use special symbols like !,#,@,%,$ etc in our Identifier.
# # 4. Identifier can be of any length.


# #DATA TYPE

# # integer can be positive neg 0
# # string print("")('')("""""") each one of em is same 
# # float  these are decimal values eg 2.99, 3.3
# # boolean True , False T and F capital me
# # none  eg a = none 

print(type(age))
print (type(age2))

# old = False
# a = None
# print(type(old))
# print(type(a))

# #print sum of two numbers
# a = 4
# b = 6
# sum = a+b
# print(sum) 
# print(a+b) #both are same

# #OPERATORS
# #arthemetic operators

# a = 5
# b = 6

# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a//b) #// gives only int value
# print(a%b) # % is used when we need to find remainder it is called modular
# print(a**b) # power  operator it is 5 to the power 6

# #Relational/Comparison Operators

# a = 50
# b = 20

# print(a == b) #== is used for saying equal to
# print(a != b) #! is used to say not != is not equal to 
# print(a >= b) #True 
# print(a > b)

# #assignment operators
# num = 10
# num += 10 #we can use any arthematic opr in this
# print("num:", num) #20

# #Loical operators
# #not, and , or

# print(not False)
# print(not True)

# c = 10
# d = 40
# print( not c>d)
# print (not c<d)

# # val1 = True
# # val2 = True
# # print("and operator:", val1 and val2) #true

# # val1 = True
# # val2 = False
# # print("and operator:", val1 and val2 ) #False

# val1 = True
# val2 = False
# print("or operator:", val1 or val2 ) #False

# #AND OPERATOR DONO VALUE TRUE HONE PR HI TRUE DEGA NI TO FALSE
# #OR OPERATOR KISI BHI EK VAL TRUE ONE PR OVERALL RESULT TRUE DE DEGA

#TYPE CONVERSION 
# a = int("2")
# b = 6
# print(a+b) #8
# print(type(a)) #int



#INPUT IN PYTHON
# input("enter your name: ") terminal m name daalne ka option aayega
name = input("enter your name: ")
print("welcome", name)

# input() statement is used to accept values (using keyboard) from User
# input() result for input is always str
# int(input()) #int
# float(input()) #float

val = input("enter some value")
print(type(val), val)




