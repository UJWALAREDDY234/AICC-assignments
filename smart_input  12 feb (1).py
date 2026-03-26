# Assignment: Smart Input Program

def categorize_age(age):
    if age < 13:
        return "Child"
    elif age < 20:
        return "Teenager"
    elif age < 60:
        return "Adult"
    else:
        return "Senior"

# Taking user input
name = input("Enter your name: ")
age = int(input("Enter your age: "))
hobby = input("Enter your hobby: ")

# Categorize age
category = categorize_age(age)

# Personalized message
print("\n=== Personalized Message ===")
print(f"Hello {name}!")
print(f"You are {age} years old, which means you are an {category}.")
print(f"It's great that you enjoy {hobby}. Keep doing what you love!")