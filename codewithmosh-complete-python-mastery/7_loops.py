# For Loop
attempts = 3
string = "Hello World"

for attempt in range(1, attempts + 1):
    print(f"Attempt {attempt}:")
    for char in string:
        if char.lower() != " ":
            print("*", end="")
        else:
            print(" ", end="")
    print()  # New line after each attempt
else:
    print("Print Done")  # Only executed if the loop completes without a break

# While Loop
while True:
    command = input(">>> ")
    if command.lower() == "exit":
        break
    else:
        print("$ECHO:", command)
