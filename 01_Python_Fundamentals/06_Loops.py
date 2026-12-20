"""
Loop - Loops allow you to execute the same block of code repeatedly, without writing it again & again. There are two main types of loops in Python: for loops and while loops.

for loop - Iterates over a sequence (like a list, tuple, or string) and executes a block of code for each item in the sequence. Here's an example:
"""
fruits = ["apple", "banana", "cherry"]
# for fruit in fruits:
#     print(fruit)


"""
Understanding range() Range is a built-in function in Python that generates a sequence of numbers. It is commonly used in for loops to iterate over a specific range of values. The range() function can take one, two, or three arguments:
range(start, stop, step) start: The starting value of the sequence (inclusive). If not specified, it defaults to 0.
stop: The ending value of the sequence (exclusive). This argument is required.
step: The difference between each number in the sequence. If not specified, it defaults to 1. 
"""
print(list(range(5)))
print(list(range(1, 6)))
print(list(range(1, 10, 2)))
print(list(range(10, 0, -2)))

# [0, 1, 2, 3, 4]
# [1, 2, 3, 4, 5]
# [1, 3, 5, 7, 9]
# [10, 8, 6, 4, 2]

# for i in range(1, 6):
#     print(i)

# Loop through a list
employees = ["John", "Jane", "Mike", "Emily"]

for emp in employees:
    print(emp)

# Loop through a string
for char in "Hello, World!":
    print(char)


# while loop - Repeats a block of code as long as a specified condition is True. Here's an example:

count = 0 #Initialize variable.
while count < 5: #Check condition.
    # print(count) # Print current value.
    count += 1 # Increase value by one.

# Repeat until condition becomes false.


''' Difference Between for and while
for loop - Iterating over sequences, while loop - Repeating a block of code until a condition is met.
for loop - Often known from iterable objects, while loop - Often known from conditional statements.
for loop - Often automatic through iteration , while loop - Often manual through condition checking.
for loop - Usually handled by iterable objects, while loop - Usually handled by conditional statements. 

Loop Control Statements - Python provides three important statements to control loops.
break statement - Terminates the loop and transfers control to the statement immediately following the loop.
continue statement - Skips the rest of the code inside the loop for the current iteration and moves to the next iteration.
pass statement - Does nothing and is used as a placeholder when a statement is required syntactically but no action is needed.
'''
# A. break Stops the loop immediately.

for i in range(1, 10):
    if i ==7:
        break
    # print(i)

# B. continue - Skips the current iteration and moves to the next iteration.

for i in range(1, 10):
    if i == 7:
        continue
    print(i)

# C. pass - Does nothing. It is used as a placeholder when you want to write the code later.
for i in range(1, 10):
    if i == 7:
        pass
    print(i)

# Nested Loops - A loop inside another loop is called a nested loop.
for i in range(1, 4):
    for j in range(1, 3):
        print(f"i: {i}, j: {j}")
