# def add_two_numbers(num1, num2):
#     return num1 + num2

# try:
#     first_number = float(input("Enter the first number: "))
#     second_number = float(input("Enter the second number: "))


#     result = add_two_numbers(first_number, second_number)
#     print(f"The sum of {first_number} and {second_number} is {result}")

# except ValueError:
#     print("Please enter valid numbers.")
# ODD EVEN CHECKER
# Take input from the user and convert it to an integer
# try:
#     number = int(input("Enter an integer: "))
#     if number % 2 == 0:
#         print(f"{number} is an Even number.")
#     else:
#         print(f"{number} is an Odd number.")

# except ValueError:
#     print("Please enter a valid whole number")
# FACTORIAL
# Take input from the user
# try:
#     number = int(input("Enter a positive integer: "))
#     if number < 0:
#         print("Factorial does not exist for negative numbers.")
#     elif number == 0:
#         print("The factorial of 0 is 1.")
#     else:
#         factorial = 1
#         for i in range(1, number + 1):
#             factorial = factorial * i
            
#         print(f"The factorial of {number} is {factorial}")

# except ValueError:
#     print("Please enter a valid whole number.")
# FIBONACCI SEQUENCE
# Take input from the user for the number of terms
# try:
#     terms = int(input("How many terms of the Fibonacci sequence would you like? "))

#     if terms <= 0:
#         print("Please enter a positive integer greater than 0.")
#     elif terms == 1:
#         print("Fibonacci sequence up to 1 term: [0]")
#     else:
#         fib_sequence = [0, 1]
#         for i in range(2, terms):
#             next_term = fib_sequence[-1] + fib_sequence[-2]
#             fib_sequence.append(next_term)
            
#         print(f"Fibonacci sequence ({terms} terms): {fib_sequence}")

# except ValueError:
#    print("Please enter a valid whole number.")
# STRING REVERSE
# Take input from the user
# user_string = input("Enter a string to reverse: ")
# reversed_string = user_string[::-1]
# print(f"Reversed string: {reversed_string}")
# PALLINDROME
# Take input from the user
# user_input = input("Enter a word or phrase to check: ")
# cleaned_string = "".join(char.lower() for char in user_input if char.isalnum())

# reversed_string = cleaned_string[::-1]
# if cleaned_string == reversed_string:
#     print(f"Yes! \"{user_input}\" is a palindrome.")
# else:
#     print(f"No. \"{user_input}\" is not a palindrome.")
# LEAP YEAR
# Take input from the user
# try:
#     year = int(input("Enter a year: "))
#     if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#         print(f"{year} is a leap year!")
#     else:
#         print(f"{year} is not a leap year.")

# except ValueError:
#     print("Please enter a valid year as a whole number.")
# ARMSTRONG
# Take input from the user
try:
    user_input = input("Enter an integer to check: ")
    number = int(user_input)
    if number < 0:
        print("Please enter a positive integer.")
    else:
        num_digits = len(user_input)
        armstrong_sum = sum(int(digit) ** num_digits for digit in user_input)
        if armstrong_sum == number:
            print(f"Yes! {number} is an Armstrong number.")
        else:
            print(f"No. {number} is not an Armstrong number.")

except ValueError:
    print("Please enter a valid whole number.")