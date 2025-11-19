# a = input("enter a colour : ")
# if(a=="red"):
#     print("stop")
# elif(a == "yellow"):
#     print("get ready")
# elif( a == "green"):
#     print("go")
# else:print("invalid colour")








# swapping two variables using third variable
# x = int(input("enter x : "))
# y = int(input("enter y : "))
# temp = x 
# x = y 
# y = temp 
# print("after swapping")
# print(" x = " , x) 
# print(" y = " , y)






# a = int(input("enter a year : "))
# if( a%4 == 0 and a%100 != 0 or a%400==0 ):
#     print("its aleap year")
# else:
#     print("not a leap year")









# swapping using only 2 variables
# x=int(input("pease enter ano:"))
# y=int(input("please entea another no: "))
# x = x + y
# y = x - y
# x = x - y
# print(x)
# print(y)






# swapping without using operator and third variable
# x=10
# y=20
# x=x^y
# y=x^y
# x=x^y
# print(x)
# print(y)


# x = ("pratyush" , "ishaan")
# t=(1,2,3,4)
# print(t[0:3])
# print(x[0:2])
# print(x*2)
# print(x+t)





# t1 = ( 3.2 , 5 , "Examination", 1+2j, 4.6)
# t2 = ( 5 , "vityarthi", 8.5)

# print("t1[0:3]=" ,t1[0:3])
# print(t2[1:])
# print(t1*2)
# print(t1 + t2)
# print(t2[1]+ " " + t1[2])






# x = input(" enter your department : ")
# if(x == "IT" or x == "HR"):
#     print("Full Access")
# elif(x == "employee" ):
#     print("Limited Access")
# else:
#     print("No Access")












# import matplotlib.pyplot as plt
# import numpy as np
# test1_scores = [ 85 , 90 , 78 , 92]
# test2_scores = [ 90 , 88 , 85 , 95 ] 
# test3_scores = [ 75 , 92 , 80 , 88]
# test4_scores = [ 25 , 32 , 40 , 48]
# subjects = [ "s1","s2","s3","s4"]
# plt.bar(np.arange(len(test1_scores)),test1_scores,tick_label=subjects )
# plt.bar(np.arange(len(test2_scores)),test2_scores,tick_label=subjects )
# plt.bar(np.arange(len(test3_scores)),test3_scores,tick_label=subjects )
# plt.bar(np.arange(len(test4_scores)),test4_scores,tick_label=subjects )
# plt.title("bar plot")





cars = ["bmw","mk4","lexus"]
cars[1] = ("suzuki")
print(cars)