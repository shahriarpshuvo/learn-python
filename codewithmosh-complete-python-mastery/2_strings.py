my_string = "Hello, world!"

# Built-in String Methods
print(my_string.upper())
print(my_string.lower())
print(my_string.title())
print(my_string.strip())
print(my_string.lstrip())
print(my_string.rstrip())
print(my_string.split(","))
print(my_string.replace("world", "Python"))
print(my_string.find("world"))
print(my_string.count("l"))
print(my_string.isalpha())
print(my_string.isdigit())
print(my_string.isalnum())
print(my_string.startswith("Hello"))
print(my_string.endswith("world!"))
print(my_string.strip())
print("!" in my_string)
print("!" not in my_string)


# String Manipulation - Indexing and Slicing
print(len(my_string))
print(my_string[0])
print(my_string[-1])
print(my_string[0:5])  # or, my_string[:5]
print(my_string[7:])
print(my_string[::2])  # This will print every second character
print(my_string[::-1])  # Reverse String


# String Concatenation
str1 = "Hello"
str2 = "world"
str3 = str1 + " " + str2
print(str3)
print(str1 * 3)


# String Formatting
name = "Alice"
age = 30
print("My name is {} and I am {} years old.".format(name, age))
print(f"My name is {name} and I am {age} years old.")  # f-string: recommended
# Legacy Formatting: s - string, d - integer, f - float
print("My name is %s and I am %d years old." % (name, age))
print("My name is %10s and I am %5.2f years old." % (name, age))
