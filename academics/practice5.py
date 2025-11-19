# #print numbers from 1 to 100
# i = 1
# while i <= 100:
#     print(i)
#     i += 1


# #from 100 to 1
# i = 100
# while i>=1:
#     print(i)
#     i-=1



# multiplication table of number n


# n = int(input("please enter a number : "))
# i = 1     
# while i<=10:
#     print(n*i) 
#     i+=1





i = 1            #INITIALIZING
while i <=10:    #CONDITION
    print(i**2)  
    i+=1         #UPDATE




nums = [ 1,4,9,16,25,36,49,64,81,100]
heroes = ["a","b","c","d","e","f"]
i = 1
#THIS IS TRAVERSING
while i<len(heroes):
    print(heroes[i])
    i+=1



# CHECK IF NUMBER N IS PRESENT IN TUPLE OR NOT
a = (1,4,5,6,7,8,9)
x = 1
i = 0
while i < (len(a)):
    if(a[i]==x):
        print("found")
    i += 1