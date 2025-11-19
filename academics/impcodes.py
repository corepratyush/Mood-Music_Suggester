

#palindrome
x=(input("please enter string: "))
z=(x[::-1])
# print(z) it is for only reverse
if(z==x):
    print("p")
else:
    print("np")    



#FACTORIAL
x=int(input("please enter ano:"))
factorial=1
for i in range(1,x+1):
    factorial=factorial*i
print(factorial)    









#FIBONACCI
x=[0,1]
n=int(input("please enter a no: "))
for i in range(n+1):
    a=x[i]+x[i+1]
    x.append(a)
print(x)    










