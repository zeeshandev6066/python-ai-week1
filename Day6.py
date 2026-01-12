# Today’s Goal

# Combine everything you learned into one complete workflow:
# Read data → Process → Save output
# This is how real AI scripts work.


#TASK (Must Do)

# Step 1: Create input file

# Create numbers.txt

# 10
# 20
# 30
# 40
# 50

# Step 2: Python Script (day6_project.py)

def read_numbers(filename):
    numbers = []
    with open(filename, "r") as file:
        for line in file:
            numbers.append(float(line.strip()))
    return numbers


def calculate_average(numbers):
    return sum(numbers) / len(numbers)


def save_result(filename, average):
    with open(filename, "w") as file:
        file.write(f"Average is: {average}")


# Workflow
nums = read_numbers("numbers.txt")
avg = calculate_average(nums)
save_result("result.txt", avg)

print("Average calculated and saved!")


# Step 3: Output

# File result.txt will contain:

# Average is: 30.0


# Why This Matters
# You just created:

# Functions
# File handling
# Data processing
# Output saving

# This is a mini AI pipeline.

