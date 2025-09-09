# Task 1: Create a Contact Book (data structure)

contacts = { "Mohamed" : "01234567891",
            "Ahmed" : "01234567890",
            "Abdo" : "01234567892" }

print("Contacts in the contact book: ")
for name in contacts.keys():
    print(name)

search_name = input("\nEnter the name: ")
if search_name in contacts:
     print(f"{search_name} is his phone number is: {contacts[search_name]}\n")
else:
    print("The name is not found in the contact book\n")

# --------------------------------------

# Task 2: Student Grades (data structure)

students = [ 
    {"name" : "Mohamed", "grades" : [99,85,92]},
    {"name" : "Ahmed", "grades" : [91,71,80]},
    {"name" : "Abdo", "grades" : [77,80,95]}
]

for student in students:
    avg = sum(student["grades"]) / 3
    print(f"{student["name"]}: Average Grade = {avg:.2f}\n")

# -------------------------------------

        # Session 4 task :
# Task: Prime Number Checker (functions task)
def is_prime(n):
    if n <= 1:
        return False
    for x in range(2, int(n**0.5) + 1):
        if n % x == 0:
            return False
    return True

num = int(input("Emter a number to check if it is prime or not: "))

if is_prime(num):
    print(f"{num} is a prime number\n")
else:
    print(f"{num} is not a prime number\n")

# -------------------------------------

# Task: Custom Calculator  (functions task)

def calculator (a, b, operation):
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b == 0:
            return "Not allow division by zero!"
        else:
            return a / b
    else:
        return "Invalid operation!"
    
print(f"Sum = {calculator(3, 7, "add")}\n")
print(f"Subtraction = {calculator(3, 7, "subtract")}\n")
print(f"Multiplication = {calculator(3, 7, "multiply")}\n")
print(f"Division = {calculator(4, 2, "divide")}\n")
print(f"Division = {calculator(4, 0, "divide")}\n")