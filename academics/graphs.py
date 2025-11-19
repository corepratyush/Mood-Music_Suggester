# # import matplotlib.pyplot  as plt
# # x = [1,2,3,4]
# # y = [4,3,2,1]
# # plt.plot(x,y)
# # plt.show()




# import matplotlib.pyplot as plt
# x1 = [3,5,7,9]
# y1 = [2,4,6,8]
# plt.plot(x1,y1)

# x2 = [1,2,3,4]
# y2 = [9,8,7,6]
# plt.plot(x2,y2)
# plt.xlabel("daksh" , fontsize = 12)
# plt.ylabel("pratyush", fontsize = 12)
# plt.title("motherfuckers", color ="green")
# plt.show()




# #data plotting
# import matplotlib.pyplot as plt
# x = [1,2,3,4,5]
# y = [ 3,2,4,5,6]
# plt.plot(x,y)
# plt.show()




# import matplotlib.pyplot as plt
# x = [1,2,3,4]
# y = [1,2,3,4]
# plt.plot(x,y)
# plt.xlabel("x axis")
# plt.ylabel("y axis")
# plt.show()




# import matplotlib.pyplot as plt
# x = [1,3,5,7,9]
# y = [2,4,6,8,0]
# plt.plot(x,y, color ="green" , linestyle = "dashed", linewidth = 3 , marker = "o" , markerfacecolor = "blue" , markersize = 12)
# plt.xlabel("x")
# plt.ylabel("y")
# plt.title("my first graph", fontsize = 50 ,  color = "blue")
# plt.show()




# import matplotlib.pyplot as plt
# x1  = [1,2,3,4,5]
# y1 = [5,4,3,2,1]
# plt.plot(x1,y1 , color = 'green')
# x2 = [8,3,4,2,1]
# y2 = [4,2,8,9,0]
# plt.plot(x2,y2)
# plt.xlabel("x")
# plt.ylabel("y")
# plt.title("ttwo line graph")
# plt.show()




# import matplotlib.pyplot as plt
# x1 = [1,2,3,4]
# y1 = [1,2,3,4]
# plt.plot(x1,y1, label = "line 1")
# x2 = [1,2,3,4]
# y2 = [4,3,2,1]
# plt.plot(x2,y2, label = "line 2")
# plt.xlabel('x – axis')
# plt.ylabel('y – axis')
# plt.title('Two lines on same graph!')
# plt.legend()
# plt.show()




# import matplotlib.pyplot as plt
# import numpy as np
# y = [3,4,5,6]
# abc = [ "one", "two", "three", "four"]
# plt.bar(np.arange(len(y)),y,tick_label = abc, width=0.4)
# plt.show()





# import matplotlib.pyplot as plt
# x1 = [1,2,3,4]
# y1 = [2,3,4,5]
# plt.plot(x1,y1, label = "line1")
# x2 = [4,3,2,1]
# y2 = [0,7,5,3]
# plt.plot(x2,y2 , label = "line2")
# plt.xlabel("x axis")
# plt.ylabel("y axis")
# plt.title("two linws on the same graph")
# plt.legend()
# plt.show()

# import matplotlib.pyplot as plt
# import numpy as np
# y1= [5,3,8,1]
# y2 = [10,4,9,2]
# x1 = [1,2,3,4]
# x2 = [4,3,2,1]
# abc = [ "daksh", "pratyush", "atul", "ansh"]
# plt.bar(np.arange(len(y1)),y1,tick_label = abc , width = 0.8)
# plt.bar(np.arange(len(y2)),y2,tick_label = abc , width = 0.4)
# plt.bar(np.arange(len(x1)),x1,tick_label = abc , width = 0.4)
# plt.bar(np.arange(len(x2)),x2,tick_label = abc , width = 0.2)
# plt.title("satisfied with vit bhopu")
# plt.xlabel("x axis")
# plt.ylabel("y axis")
# plt.legend(labels = ['a','b','c','d'])
# plt.show()




# import matplotlib.pyplot as plt
# import numpy as np
# from mpl_toolkits import mplot3d
# plt.axes(projection = "3d")
# x = [1,2,3,4,5]
# x1 = [3,5,2,9,1]
# y = [3,2,4,1,7]
# y1 = [4,2,7,5,8]
# z = [8,3,5,2,3]
# z1 = [5,3,9,1,6]
# plt.legend(labels = "a")
# plt.plot(x,y,z)
# plt.plot(x1,y1,z1)
# plt.title("chodbhhanda" ,  fontsize = "30")
# plt.xlabel("gandu")
# plt.ylabel("gandu")
# mplot3d.axes3d 
# plt.show()


import matplotlib.pyplot as plt



y1 =[1,2,3,4,5]
x1= [1,4,9,16,25]
plt.plot(x1,y1, label='oye')
 

y2= [2,4,6,8,10]
x2= [1,2,3,4,5]
plt.plot(x2,y2, label= 'bsdk')

plt.xlabel('x-axis')
plt.ylabel('y-axis')

plt.title("two lines on same graph")
plt.legend()
plt.show()