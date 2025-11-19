#SETS
set1 = {1, 2, 3}
set2 = {3, 4, 5}
set1.update(set2)
print(set1)




# set1.remove(6)
# print(set1) #gives an error




set1.discard(6)
print(set1)




set1.pop()
print(set1)



set1 = {1, 2, 3}
set2 = {3, 4, 5}
union_set = set1.union(set2)
print(union_set)



# Subset and Superset
set1 = {1, 2}
set2 = {1, 2, 3, 4}
print(set1.issubset(set2))
print(set2.issuperset(set1))



set1 = {1, 2, 5}
set2 = {1, 2, 3, 4}
print(set1.issubset(set2))
print(set2.issuperset(set1))



# Check Membership
set1 = {1, 2, 3, 4}
print(2 in set1)    
print(10 in set1)
print(2 not in set1)
print(10 not in set1)  

#Clearing a set
set1={1,2,3,4}
print(set1)       #{1,2,3,4}
set1.clear()
print(set1)  	#set()



#Copying a set
s1={1,2,3,4,5}
print(s1)  #{1, 2, 3, 4, 5}
s2 = s1.copy()
print(s2)  #{1, 2, 3, 4, 5}



#length of the set
s1={1,2,3,4,5}
print(len(s1))




# isdisjoint()-Returns True if two sets have null intersection
#if no common elements then true otherwise false
set1 = {1, 2}
set2 = {1, 2, 3, 4}
print(set1.isdisjoint(set2))

set1 = {5,6,7,8}
set2 = {1,2,3,4}
print(set1.isdisjoint(set2))









# all() - Returns True if all the elements are true 
set1 = {5,6,7,8}
print(all(set1))

set1 = {0,5,6,7,8}
print(all(set1))






# any() - Returns True if any of the elements are true
set1 = {5,6,7,8}
print(any(set1))
set1 = {0,5,6,7,8}
print(any(set1))





# max()
set1 = {0,5,6,7,8}
print(max(set1))




# min()
set1 = {0,5,6,7,8}
print(min(set1))




# sorted() - returns a new list, not a set.
my_set = {5, 1, 4, 3, 2}
sorted_list = sorted(my_set)
print("Sorted List:", sorted_list) 




# sum()
set1 = {1, 3, 5}
print(sum(set1))


# enumerate() - Returns an 
# enumerate object that contains index and 
# value of the set as a pair
set1 = {1, 3, 5} 
for i in enumerate(set1):	
  print(i)



# Sets in Python are unordered collections, so their elements
#  don't have a fixed position.
my_set = {5, 1, 4, 3, 2}
print(my_set)





# 2. You are given two sets of students:
# Write the Python code to solve these problems and explain the outputs.
# students_enrolled_in_python = {'Alice', 'Bob', 'Charlie', 'David', 'Eva'}
# students_enrolled_in_java = {'Charlie', 'David', 'Fiona', 'George', 'Henry'}
# Perform the following operations using Python sets and answer the questions:

# Identify students who are enrolled in both Python and Java courses.
# Find students who are enrolled in either Python or Java but not both.
# Determine the total number of unique students across both courses.


