import numpy as np

import random
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt


def generate_random_2d():
    arr = np.random.randint(0, 3, size=(20, 20))

    return arr


def count_similar_neighbors(grid, x, y):
    similar_count = 0
    total_count = 0
    current_color = grid[x][y]
    rows = len(grid)
    cols = len(grid[0])

    for dx in range(-1, 2):
        for dy in range(-1, 2):
            if dx == 0 and dy == 0:
                continue
            neighbor_x = (x + dx) % rows
            neighbor_y = (y + dy) % cols
            total_count += 1
            if grid[neighbor_x][neighbor_y] == current_color:
                similar_count += 1

    return similar_count, total_count


def is_happy(grid, x, y, tol):
    similar_count, total_count = count_similar_neighbors(grid, x, y)

    if total_count == 0:
        return True

    ratio = similar_count / total_count

    return ratio >= tol


def find_all_zeros_coordinates(array):
    array_of_zeros_with_their_coordinates = []
    for dx in range(len(array)):
        for dy in range(len(array[dx])):
            if array[dx][dy] == 0:
                array_of_zeros_with_their_coordinates.append({"x": dx, "y": dy})

    return array_of_zeros_with_their_coordinates


def find_all_unhappy_coordinates(array):
    array_of_unhappy_with_their_coordinates = []
    for dx in range(len(array)):
        for dy in range(len(array[dx])):
            if not is_happy(array, dx, dy, 0.2) and array[dx][dy] != 0:
                array_of_unhappy_with_their_coordinates.append({"x": dx, "y": dy})

    return array_of_unhappy_with_their_coordinates


def find_free_place_for_unhappy(array, x, y):
    updated_array = array
    random_coordinates = random.choice(find_all_zeros_coordinates(updated_array))
    updated_array[random_coordinates['x']][random_coordinates['y']] = updated_array[x][y]
    updated_array[x][y] = 0

    return updated_array


def take_unhappy_and_move_to_free_place(array):
    unhappy_coordinates = find_all_unhappy_coordinates(array)
    if not unhappy_coordinates:
        return array

    random_coordinates = random.choice(unhappy_coordinates)
    return find_free_place_for_unhappy(array, random_coordinates['x'], random_coordinates['y'])


def run_until_all_happy():
    array = generate_random_2d()
    unhappy_counts = []

    steps = 0

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))

    img = ax1.imshow(array, cmap='magma')
    ax1.set_title('Initial Grid')
    cbar = plt.colorbar(img, ax=ax1)

    ax2.set_title('Unhappy Agents Over Time')

    while find_all_unhappy_coordinates(array):
        unhappy_count = len(find_all_unhappy_coordinates(array))
        unhappy_counts.append(unhappy_count)

        steps += 1

        saved_array = take_unhappy_and_move_to_free_place(array)
        img.set_array(saved_array)

        ax2.plot(unhappy_counts, color='red')
        ax2.set_xlabel('Steps')
        ax2.set_ylabel('Number of Unhappy')

        plt.pause(0.000000000000000000000000000000000000001)
        array = saved_array

    print(steps)
    plt.show()


run_until_all_happy()


