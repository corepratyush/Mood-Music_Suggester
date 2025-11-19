# a = input(" movie 1 : ")
# b = input(" movie 2 : ")
# c = input(" movie 3 : ")

# list = [a,b,c]
# print(list)

# #one more way
# movies = []
# movies.append(a)
# movies.append(b)
# movies.append(c)
# print(movies)


# WAP to check if a list contains a palindrome of elements. (Hint: use copy( ) method)
x = [1,2,3,4,3,2,1]
copy = x.copy()
copy.reverse()
if(copy == x):
    print("palindrome")
else:
    print("not apalindromne")

#list ka copy bna ek variable me store krke us variable ko reverse kr dena h fir if else lga dena h
y = ["a","a","h","a","a"]
copy_y = y.copy()
copy_y.reverse()
if(copy_y == y):
    print("p")
else:
    print("np") 


# WAP to count the number of students with the "A" grade in the following tuple.
# A ["C" "D" "A" "A" "B" "R" "A"]

list = ["C","D","A","A","B","B","A"]
# print(list.count("A")) 3
list.sort()
print(list)

# [a,b,c,d] = [1,2,3,4]
# print(a) this gives its respective value eg a = 1


# swapping
a = 2
b = 3
# t = a
# a = b
# b = t
# print("a ; " , a)
# print("b : " , b)
(a,b) = (b,a)
print("a ; " , a)
print("b : " , b)


































