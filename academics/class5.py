# Creating a nested Dictionary classroom
classroom = {
    "A": {"age": 14, "grade": "8th", "subjects": ["Math", "Science", "English"]},
    "B": {"age": 15, "grade": "9th", "subjects": ["History", "Math", "Geography"]},}
print(classroom)
print(type(classroom))



# Add a new student to the dictionary
new_student_name = "C"
if new_student_name not in classroom:
    classroom[new_student_name] = {"age": 14, "grade": "8th", "subjects": ["Math", "English", "Art"]}
    print(f"Student {new_student_name} added.")
else:
    print(f"Student {new_student_name} already exists.")




# Update the grade of an existing student.
existing_student_name = "A"
if existing_student_name in classroom:
    classroom[existing_student_name]["grade"] = "9th"   
    print(f"Grade of {existing_student_name} updated to 9th.")
else:
    print(f"Student {existing_student_name} not found.")






#A nested dictionary represents a department with Employee details. Perform the following operations.
# Creating Empty Dictionary
employees = {}
# 1. Add New Employees
employees[101] = "HR"
employees[102] = "Finance"
employees[103] = "IT"
employees[104] = "IT"

print("After adding employees:")
print(employees)






 # 2. Remove an Employee
removed = employees.pop(102, None)  # Removes employee 102
print("\nAfter removing employee 102:")
print(employees)





# 3. Find Department of a Given Employee ID
emp_id = 103
print("\nSearching for Employee ID:", emp_id)
if emp_id in employees:
    print("Department:", employees[emp_id])
else:
    print("Employee ID not found.")





# 4. List All Employees in a Specific Department
search_department = "IT"
print("\nEmployees in department:", search_department)

for eid, dept in employees.items():
    if dept == search_department:
        print("Employee ID:", eid)






#4. A store manages its inventory using a dictionary. 
# Each product has a unique Product ID as the key, and its details like name, price, and stock are stored as a nested dictionary. 
# Implement the following operations using dictionary methods:
# 1. Add a New Product. 
# 2. Add the product - if already exists, use setdefault to ensure the price and stock have default values.
# 3. Check Product Availability using its Product ID.
# 4. List All Products with their details
# 5. Retrieve a Product’s Price
# 6. Update the stock by increasing and decreasing the stock of a specific product.
# 7. Remove a Product using its Product ID.
# 8. Clear Inventory



inventory = {
    "productA":{ "ID":101 , "name": "smartphone" , "price": 10000 , "stock":60},
    "productB":{ "ID":102 , "name": "charger" , "price": 100 , "stock":69}
}  
print(inventory)


# 1. Add a New Product. 
# prod_id = int(input("Enter new Product ID: "))
# name = input("Enter product name: ")
# price = float(input("Enter product price: "))
# stock = int(input("Enter stock quantity: "))

# inventory[prod_id] = {"name": name, "price": price, "stock": stock}

# print("\nUpdated Inventory:")
# print(inventory)




# Add the product - if already exists, use setdefault to ensure the price and stock have default values.
inventory = {
    101: {"name": "Pen", "price": 10, "stock": 50},
    102: {"name": "Book", "price": 120, "stock": 30}
}

prod_id = int(input("Enter Product ID: "))

# If product exists, set default values for price & stock
inventory.setdefault(prod_id, {"name": "Unknown", "price": 0, "stock": 0})
print("\nInventory After setdefault():")
print(inventory)



