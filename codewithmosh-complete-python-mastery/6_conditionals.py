weather = "sunny"
temperature = 30

if weather == "sunny" and temperature > 25:
    print("It's a nice sunny day!")
elif weather == "rainy" or temperature < 10:
    print("It's a rainy day.")
elif weather == "sunny" and temperature < 10:
    print("Sunny but cold")
else:
    print("It's not a nice day.")

# Ternary Operator:
cgpa = 3.5
age = 24
message = (
    "Accepted"
    if cgpa > 3.0 and age > 20
    else ("Not Accepted" if cgpa > 3.0 else "CGPA too low")
)
print(message)

# Chining Comparison Operators
print(1 <= 2 <= 3)  # True
print(1 <= 3 >= 5)  # False
