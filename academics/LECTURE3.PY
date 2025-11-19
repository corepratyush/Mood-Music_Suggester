#LIST
# marks = [1,2,3,4]
# print(type(marks))
# print(marks)
# print(marks[1])
# print(marks[2:3])
# #strings are immutable but list is mutable
# marks[1] = "pratyush" this is mutation
# print(marks[1])


#LIST METHODS
# list = [3,1,2,4]
# list.append(5)
# print(list) #adding a value in the list
# list.sort() #sorts in ascending order
# print(list)
# print(list.sort(reverse = True))
# print(list)


# list2 = ["banana","apple","monkey","grapes","dogs"]
# print(list2.sort())
# print(list2)
# print(list2.reverse())
# print(list2)

list = [1,2,4,7,3]
list.remove(1)
print(list)
list.pop(2)
print(list)

#TUPLE 
# a built in data type that let us create immutable sequences of values
# in this we ue parenthesis () in list we use[]

tup = (1,2,3,4,5,6,6,6,6)
print(type(tup))
print(tup[1]) #2
# for single value in tuple we should always add comma after it
# tup2 = (1 ,)
print(tup.index(2))
print(tup)
print(tup.count(6))