# Learn:

# Lists
# Dictionaries
# Tuples
# Sets

# Today’s Goal
# By the end of Day 4, you will:
# Understand lists, dictionaries, tuples, sets
# Store and organize data like real AI projects do


# Lists (Most Used)
# Used to store multiple values.

numbers = [10, 20, 30, 40]
print(numbers[0])


# Looping through a list:

for n in numbers:
    print(n)


# Dictionaries (Very Important)
# Used to store key–value data.

student = {
    "name": "Talha",
    "age": 22,
    "skills": ["Python", "AI"]
}

print(student["name"])
print(student["skills"])


# Tuples (Read-Only Lists)

coordinates = (10, 20)
print(coordinates[0])


#Sets (Unique Values)

skills = {"Python", "AI", "Python"}
print(skills)  # Duplicate removed


# Practice Tasks (Must Do)

#Task 1: List Loop

marks = [70, 80, 90]
total = 0

for m in marks:
    total += m

print(total)


# Task 2: Dictionary Access

person = {
    "name": "Ali",
    "city": "Lahore"
}

print(person["city"])


#Task 3: List of Dictionaries (AI-Style Data)

students = [
    {"name": "A", "score": 85},
    {"name": "B", "score": 92}
]

for s in students:
    print(s["name"], s["score"])



# Mini Challenge (Optional)

# Create a dictionary for:
# name
# age
# list of skills
# Print each value.

person = {
    "name": "Talha",
    "age": 22,
    "skills": ["Python", "AI", "Machine Learning"]
}

print("Name:", person["name"])
print("Age:", person["age"])
print("Skills:", person["skills"])


# Output
# Name: Talha
# Age: 22
# Skills: ['Python', 'AI', 'Machine Learning']

# Bonus (Print skills one by one)

for skill in person["skills"]:
    print(skill)
