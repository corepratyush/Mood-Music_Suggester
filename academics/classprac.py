#create a list of numbers 1 to 10
num = [1,2,3,4,5,6,7,8,9,10]


# create a list of strings with car name
cars = ["bmw","mk4","lexus"]


#create a mixed type of list
list = [1,"banana",23,"laptop"]


#modifying by indexing
list = [1,"banana",23,"laptop"]
list[2] = "lemon"
print(list[2])


#inserting an element (using append)
cars = ["bmw","mk4","lexus"]
cars.append("merc")
print(cars)


#adding two lists
cars.append(list)
print(cars)


#finding mis and max values
num = [1,2,3,4,5,6,7,8,9,10]
print(max(num))
print(min(num))

num2 = [ 2,5,4,34,5,68,7,545,456]
num2.sort()
print(num2)
print(num2[-1])