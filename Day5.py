# Learn:

# Read & write files
# CSV basics

# Today’s Goal

# By the end of Day 5, you will:
# Read from files
# Write to files
# Understand how AI systems handle data input/output


#Writing to a File

with open("example.txt", "w") as file:
    file.write("Learning AI workflows with Python")
#This creates a file if it doesn’t exist.


#Reading from a File

with open("example.txt", "r") as file:
    content = file.read()

print(content)


#Reading Line by Line

with open("example.txt", "r") as file:
    for line in file:
        print(line.strip())


#Practice Tasks (Must Do)

#Task 1: Write Your Name

with open("name.txt", "w") as file:
    file.write("Talha")


#Task 2: Read and Print

with open("name.txt", "r") as file:
    print(file.read())


#Task 3: Numbers File

# Create numbers.txt

# 5
# 10
# 15
# 20


# Read and print each number.