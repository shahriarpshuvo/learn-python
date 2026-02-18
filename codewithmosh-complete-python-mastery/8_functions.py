# Regular Function with Return Value and Parameters(Including Optional)
def add(num_1, num_2=5):
    print("Adding two numbers:")
    return num_1 + num_2


print(add(1, 2))
print(add(1))
print(add(num_1=5, num_2=2))


# Variable Arguments
def add_all(*nums):
    print(f"All nums: {nums}")
    sum = 0
    for num in nums:
        sum += num
    return sum


result = add_all(1, 2, 3, 4, 5)
print(result)


# Keyword Arguments
def users(**user):
    return f"User Info: {user}"


user = users(name="Shahriar", age=25, location="Dhaka")
print(user)

# Lambda Function
lambda_add = lambda num_1, num_2: num_1 + num_2
print(lambda_add(1, 2))
