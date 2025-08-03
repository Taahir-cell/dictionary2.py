# Define a simple dictionary
my_dict = {
    "name": "Alice",
    "age": 30,
    "city": "Lagos"
}

# Ask the user to enter a key
key = input("Enter the key you want to search for: ")

# Look up the key and display the value
if key in my_dict:
    print(f"The value for '{key}' is: {my_dict[key]}")
else:
    print(f"Key '{key}' not found in the dictionary.")
