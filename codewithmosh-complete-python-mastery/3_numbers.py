import math

num_1 = 5
num_2 = 2


addition = num_1 + num_2
addition += 1

subtraction = num_1 - num_2
subtraction -= 1

multiplication = num_1 * num_2
multiplication *= 2

division = num_1 / num_2
division /= 2

floor_division = num_1 // num_2
floor_division //= 2

modulus = num_1 % num_2
modulus %= 2

exponent = num_1**num_2
exponent **= 2

print(
    f"Addition: {addition}, Subtraction: {subtraction}, Multiplication: {multiplication}, Division: {division}, Floor Division: {floor_division}, Modulus: {modulus}, Exponent: {exponent}"
)


# Number Formatting

num = 3.14159
print(round(num, 2))
print(abs(-num))
print(pow(num, 2))
print(max(num, 30))
print(min(num, 30))

print(math.sqrt(num))
print(math.ceil(num))
print(math.floor(num))
print(math.sin(num))
print(math.cos(num))
print(math.tan(num))
print(math.log(num))
print(math.pi)
print(math.e)
print(math.inf)
print(math.nan)
print(math.tau)
print(math.ldexp(num, 2))
print(math.frexp(num))
print(math.modf(num))
print(math.trunc(num))
print(math.copysign(num, 1))
print(math.factorial(4))
print(math.isclose(num, 3.14159))
print(math.isnan(num))


# Complex Numbers
complex_num = 3 + 4j
print(complex_num.real + complex_num.imag)
