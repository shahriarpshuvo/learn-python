text = "5"
num = int(text)
print("String to Integer: ", num + 1)

text = "5.5"
num = float(text)
print("String to Float: ", num + 1.33)

text = "False"
bool_value = bool(text)  # Return True
print("String to boolean: ", bool_value)
# 🚩 Falsy Values: None, 0, "", [], (), {}, set()
print(
    "All Falsy Values:",
    bool(None),
    bool(0),
    bool(""),
    bool([]),
    bool(()),
    bool({}),
    bool(set()),
)

num = 5
text = str(num)
# Due to conversion to string, we can concatenate it with other strings.
print("Number to String: " + text)
