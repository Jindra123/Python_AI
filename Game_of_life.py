# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
import time
import random

def generate_random_row():
    length = random.randint(5, 15)
    random_array = []
    for _ in range(length):
        random_element = random.choice(["\033[1;30;41m ", "\033[1;30;41m +"])
        random_array.append(random_element)
    return random_array


def step(row):
    new_row = []
    for i in range(len(row)):
        left = row[i-1] if i > 0 else "\033[1;30;41m "
        right = row[i+1] if i < len(row)-1 else "\033[1;30;41m "
        new_cell = "\033[1;30;41m +" if left != right else "\033[1;30;41m "
        new_row.append(new_cell)
    return new_row


def printrow(row):
    for cell in row:
        print(cell, end='')
        time.sleep(0.1)
    print()


initial_row = generate_random_row()
print("Start:")
printrow(initial_row)

generations = 40
current_row = initial_row
for _ in range(generations):
    current_row = step(current_row)
    printrow(current_row)
