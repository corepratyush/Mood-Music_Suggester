nested_tuple = ((10, 20, 30, 40), ('x', 'y', 'z'), (1.1, 2.2, 3.3, 4.4, 5.5))
#Write a Python expression to extract the last two elements of the first tuple inside nested_tuple using slicing.
x = nested_tuple[0][-2:]
print(x)


#Retrieve every alternate element from the third tuple.
y = nested_tuple[2][::2]
print(y)



