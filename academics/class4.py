a={1:"one",2:"two"} 
print(a[1])
print(a.items())
1 in a


# Copy - Dictionary is copied into another dictionary
b=a.copy() 
print(b)


# Add Element
a[5] = "four"
print(a)
print(a.keys())
print(a.values())
print(a.pop(5))
print(a)

# setdefault() - If key is in the dictionary, return its value. If key is not present, insert key with a
#  value of dictionary and return dictionary
b = { 1 : "one", 4 : "four"}
print(b)
a.setdefault(3,"three")
print(b)

student = {"name": "Alice", "age": 21}
print(student.setdefault("age", 25))  # Output: 21 (does not change)
print(student)  


student = {"name": "Alice", "age": 21}
print(student.setdefault("grade", "A"))  # Output: A (inserts 'grade': 'A')
print(student)  # Output: {'name': 'Alice', 'age': 21, 'grade': 'A'}




#setdefault() to initilaize the list
scores = {}
scores.setdefault("math", []).append(90)
scores.setdefault("science", []).append(85)
print(scores)  # Output: {'math': [90], 'science': [85]}



#It will add the dictionary with the existing dictionary
print(a)
c={0:"xxx"} 
a.update(c) 
print(a)



#It creates a dictionary from key and values
key = { "apple","mango"}
value = "for kids"
d = dict.fromkeys(key,value)
print(d)




#question
emp = { 10 : "dep1", 20 : "dep2", 30 : "dep3"}
print(emp)
emp[7] = "40 : Dep4"
print(emp)
print(emp.pop(1))