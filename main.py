user_input = int(input("Today I will convert a decimal number into a binary number: "))
binary_output = bin(user_input).replace("0b", "")
print(f"The binary representation of {user_input} is {binary_output}")