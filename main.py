
n = int(input("Enter your original number: "))


binary_str = bin(n)[2:]


reversed_binary = binary_str[::-1]


reversed_number = int(reversed_binary, 2)

print("Reversed Number:", reversed_number)
