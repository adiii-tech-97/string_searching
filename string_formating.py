name = "Aditya Wagh"
age = 22
city = "Nashik"

# 1.
print("Name: " + name + ", Age: " + str(age) + ", City: " + city)

# 2.
print("Name: %s, Age: %d, City: %s" % (name, age, city))

# 3.
print("Name: {}, Age: {}, City: {}".format(name, age, city))

# 4.
print(f"Name: {name}, Age: {age}, City: {city}")

# 5.
a = 10
b = 20
print(f"Sum = {a + b}")

# 6.
item = "Laptop"
price = 50000
qty = 2

print(f"""
------ Shopping Bill ------
Item      : {item}
Price     : ₹{price}
Quantity  : {qty}
Total     : ₹{price * qty}
""")