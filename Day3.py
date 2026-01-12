# Learn:

# Functions
# Parameters
# Return values


# By the end of Day 3, you will:

# Understand functions
# Write reusable code
# Think in mini-workflows (core AI skill)

# What Is a Function?
# A function is a block of code that does one job.
# 👉 AI systems are made of many small functions.


#Function Structure
def function_name(parameters):
    # code
    return result


#Learn by Example

#Simple Function

def greet():
    print("Hello, AI learner!")

greet()


#Function with Parameter

def greet(name):
    print("Hello", name)

greet("Talha")


#Function with Return (Most Important)

def square(number):
    return number * number

result = square(5)
print(result)


#Practice Tasks (Must Do)

#Task 1: Add Two Numbers

def add(a, b):
    return a + b

print(add(3, 4))

#Task 2: Check Even or Odd

def check_even(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(check_even(9))

#Task 3: Average Function

def average(numbers):
    return sum(numbers) / len(numbers)

print(average([10, 20, 30]))


# Mini Challenge (Optional)
# Create a function that:
# Takes a list of numbers
# Returns maximum number

def find_max(numbers):
    max_num = numbers[0]

    for n in numbers:
        if n > max_num:
            max_num = n

    return max_num


# Example usage
nums = [10, 25, 3, 40, 18]
print(find_max(nums))

# How it works
# Start with the first number as maximum
# Compare each number with current maximum
# Update when a bigger number is found
# Return the final maximum

# Output
# 40