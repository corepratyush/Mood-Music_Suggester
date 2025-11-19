#STRINGS

str1 = " hi i am pratyush  \n studying in vitb"
print(str1) #this is to change line



str2 = " hi i am pratyush \t  studying in vitb"
print(str2) #this is to add space




#concatenation 
str3 = "hello"
str4 = "world"
print(str3+str4)
#or 
final_str = str3+str4
print(final_str)




#length of str
str5 = "bhosduuu"
len1 = len(str5)
print(len1)



str6 = final_str + " " + str1
print(len(str6))





#INDEXING
#pratyush
#01234567 

str7 = "motherffuckers"
ch = str7[5]
print(ch)
#or
print(str7[5])





#SLICING
#syntax - str[ starting_idx : ending_idx] ending idx is not included

#ex
str8 = "makichut"
print(str8[ 1 : 5 ])
print(str8[0:5])
print(str8[ :5])




# negative index
# b h o s d i
#-6-5-4-3-2-1



#ex
str9 = "apple"
print(str9[-4:-1])





#STRING FUNCTIONS
# str = " i am a coder"
# str.endswith("er") True
# str.capitalize()  capitalizes first character
# str.replace( old,new ) replaces all occurences of old with new
# str.find( word ) returns first index of 1st occurer
# str.count("am") counts the occurence of substring in a string




#ex1
str10 = "i am a coder"
print(str10.endswith("er")) #True
print(str10.endswith("fuck"))#False

print(str10.capitalize())
print(str10) #prints original statement

print(str10.replace("a","x"))
print(str10.replace("coder","gandu"))

print(str10.find("c"))
print(str10.find("coder"))
print(str10.find("x"))

print(str10.count("am")) #count function counts th number of the same word in the string






#CONDITIONAL STATEMENTS

#if-elif-else (SYNTAX)
#if(condition):
#    Statement1       (4spaces)or(tabspace)
# eLif(condition):
#    Statement2
# else:
#    StatementN





age = 20
if(age >= 18):
    print("can vote") #the gap here is known as INDENTATION
    print("can apply for driving liscence")
    print("also can drive")
elif(age<=18):
    print("not eligible for sex") #elif coondtion is only checked when if statement give False






num = 2
if(num>=2):
    print("greater than 2")
if(num<=2):
    print("less than 2") # n number of if statements can be printed simultaneously





#agr if and elif ke saare statements false hogye tb else statement print hoga
#else humesha last m likhna h

light = "yellow"
if(light == "green"):
    print("go")
elif(light=="yellow"):
    print("wait")
elif(light=="red"):
    print("stop")
else:
    print("light is broken")

print("end of code")






age2 = 10
if(age2 >= 18):
    print("can vote")
else:
    print("can't vote")






marks = int(input("enter the marks obtained by the student"))
if (marks >=90):
    print("Grade = A")
elif(marks>=80 and marks<90):
    print("Grade=B")
elif(marks>=70 and marks<80):
    print("Grade=C")
else:
    print("Grade=D")






 #NESTING
 #if ke andr ek aur if statement likhna

age3 = 10
if(age3>=18):   
    if(age3>=80):
        print("cannot drive")
    else:
        print("can drive")
else:
    print("baccha")
    



