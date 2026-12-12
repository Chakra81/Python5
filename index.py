# Marks=95
# if Marks>=35:
#     print("Pass")
# else:
#     print("Fail")


# a = int(input("Enter a value: "))
# b = int(input("Enter b value: "))
# c = int(input("Enter c value: "))

# if a > b and a > c:
#     print("a is big")

# if b > a and b > c:
#     print("b is big")

# if c > a and c > b:
#     print("c is big")


# user = "ram"
# passs = "Ram@123"

# user_name = input("Enter the User Name: ")
# password = input("Enter the Password: ")

# if user == user_name and passs == password:
#     print("Success")
# else:
#     print("Try again")
# a = 10
# b = 10
# print(id(a))  # often same for small integers (cached by Python)
# print(id(b))
# name = "Rama Krishna"
# print("My name is {name}")
# a = "Rama Krishna" print(a) print(type(a))

# i = int(input("Enter n Value: "))
# while i <= 5:
#     print(i)
#     i += 1
#     if i == 3:
#         break
# else:
#     print("The while loop exhausted")


# i = 0
# a = "Rama krishna"
# while i < len(a):
#     if a[i] == '':
#         break



# names = ["John", "David", "James", "Jonathan"]

# # For-each style
# for name in names:
#     print(name)

# # Using index via range()
# for i in range(len(names)):
#     print(names[i])

# # While loop traversal
# i = 0
# while i < len(names):
#     print(names[i])
#     i += 1

# L = [1, 2, 3, 4, 10, 20, 30]
# L.insert(3, 24)      # insert 24 at index 3
# L.insert(100, 84)    # index > len -> appends at end
# L.insert(-100, 88)   # index <-len treated as start

# # Insert multiple elements at an index:
# # use slice assignment or extend with a slice
# L[3:3] = [100, 200]  # inserts before index 3
# print(L) 

# Build a list with n integers from user (safe approach)
# n = int(input("Enter the number of elements: "))
# lst = []
# for k in range(n):
#     ele = int(input(f"Enter element : "))
#     lst.append(ele)
# print(lst)


# Using single or double quotes
s1 = "Welcome to Python Programming"
print(s1)

# Using triple quotes (multi-line)
address = """          
#7-2,
Ramalay Street,
Vinukonda,
Guntur,
Andhra Pradesh
"""
print(address)

# Quotes inside quotes
s1 = "Welcome to 'Python' Programming"
s2 = 'Welcome to "Python" Programming'
print(s1)
print(s2)