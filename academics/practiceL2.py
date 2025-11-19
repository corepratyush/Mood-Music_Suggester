# # wap to input users first name and print its length
x = input("enter your name")
print("length of your name:", len(x))







# # # wap to find the ocuurence of '$' in string.
str = "i have 1 but $ is is not $ and $ is $ "
print(str.count("$"))








# #wap to check if a number entered by the user is odd or even
a = int(input("enter a number"))
if( a%2 == 0 ):
    print(" a = even ")
else:
    print(" a = odd ")








# #wap to find the greatest of 3 numbers entered by the user
a = int(input("enter number 1"))
b = int(input("enter number 2"))
c = int(input("enter number 3"))

if(a>b and a>c):
    print("a is gre",a)
elif(b>a and b>c):
    print("b is gre",b)
else:
    print("c is gre",c)








# #wap to check if a number is a multiple of 7 or not
m = int(input(" enter a number = "))
if( m%7 == 0):
    print(" m is a multiple of 7 " , m)
else:
    print(' m is not a multiple of 7')










print(' r = rectangle, c = circle , s = square , t = triangle')

p = input("enter the shape code from the given statement =  ")
if(p =='r'):
   i= int(input("enter length = "))
   j= int(input("enter breadth = "))
   print(" area = ", (i*j))
elif(p =='s'):
   k= int(input("enter side = "))
   print(" area = ", (k*k))
elif(p =='t'):
   g= int(input("base= "))
   d= int(input("height= "))
   print(" area = ", (1/2*(g*d)))
else:
   r = int(input(" enter the radius = "))
   print(" area = " , 3.14*(r^2))
