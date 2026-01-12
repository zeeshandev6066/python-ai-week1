# Learn:

# if / elif / else
# Used to make decisions.

age = 18

if age >= 18:
    print("Adult")
else:
    print("Minor")

# for Loop
# Used to repeat actions.

for i in range(5):
    print(i)


#while Loop
# Runs until a condition becomes false.

count = 1
while count <= 5:
    print(count)
    count += 1

# Practice Tasks (Very Important)
#Task 1: Even / Odd Checker

num = 7

if num % 2 == 0:
    print("Even")
else:
    print("Odd")


#Task 2: Loop Through List

numbers = [10, 20, 30, 40]

for n in numbers:
    print(n)


#Task 3: Sum Numbers Using Loop

total = 0

for i in range(1, 6):
    total += i

print("Total:", total)


# Mini Challenge (Optional)
# Write a program that:
# Loops from 1 to 20
# Prints only numbers divisible by 3

for i in range(1, 21):
    if i % 3 == 0:
        print(i)


# Explanation (Quick)
# range(1, 21) → numbers from 1 to 20
# i % 3 == 0 → checks if number is divisible by 3
# print(i) → prints only those numbers

# Output
# 3
# 6
# 9
# 12
# 15
# 18