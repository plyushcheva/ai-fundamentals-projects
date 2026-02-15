import numpy as np
from utils import is_valid
import random
import sys
import time
import math
import pygame
from utils import count_conflicts


def generate_initial_state(board, original_cells, grid_size):
    new_board = board.copy()
    box_size = int(math.sqrt(grid_size))

    for box_row in range(0, grid_size, box_size):
        for box_col in range(0, grid_size, box_size):
            existing_numbers = set(new_board[box_row:box_row + box_size, box_col:box_col + box_size].flatten())
            existing_numbers.discard(0)

            numbers_to_fill = [num for num in range(1, grid_size + 1) if num not in existing_numbers]
            random.shuffle(numbers_to_fill)

            idx = 0
            for i in range(box_row, box_row + box_size):
                for j in range(box_col, box_col + box_size):
                    if (i, j) not in original_cells and new_board[i][j] == 0:
                        if idx < len(numbers_to_fill):
                            new_board[i][j] = numbers_to_fill[idx]
                            idx += 1
    return new_board


def hill_climbing_row_swap(board, original_cells, grid_size, gui_callback=None, max_iter=10000, restarts=3):
    best_board = None
    best_conflict_count = float('inf')

    restart_num = 0
    while restart_num < restarts:
        print(f"\n[Restart {restart_num + 1}/{restarts}] Starting new attempt...")
        current_board = generate_initial_state(board, original_cells, grid_size)
        current_conflicts, current_conflict_count = count_conflicts(current_board, grid_size)

        for _ in range(max_iter):
            if gui_callback:
                result = gui_callback(current_board.copy(), conflicts=current_conflicts)
                if result == 'RESTART':
                    print("[User triggered restart]")
                    break
                elif result == 'QUIT':
                    pygame.quit()
                    sys.exit()
                time.sleep(0.05)

            mutable = [(i, j) for i in range(grid_size) for j in range(grid_size)
                       if (i, j) not in original_cells and current_board[i][j] != 0]

            if len(mutable) < 2:
                break

            box_size = int(math.sqrt(grid_size))
            box_r = random.randint(0, grid_size // box_size - 1) * box_size
            box_c = random.randint(0, grid_size // box_size - 1) * box_size

            box_cells = [(i, j) for i in range(box_r, box_r + box_size)
                         for j in range(box_c, box_c + box_size)
                         if (i, j) in mutable]

            if len(box_cells) < 2:
                continue

            a, b = random.sample(box_cells, 2)
            current_board[a], current_board[b] = current_board[b], current_board[a]
            new_conflicts, new_conflict_count = count_conflicts(current_board, grid_size)

            if new_conflict_count < current_conflict_count:
                current_conflicts = new_conflicts
                current_conflict_count = new_conflict_count
            else:
                current_board[a], current_board[b] = current_board[b], current_board[a]

            if current_conflict_count == 0:
                print("Found perfect solution!")
                break

        if current_conflict_count < best_conflict_count:
            best_board = current_board.copy()
            best_conflict_count = current_conflict_count

        restart_num += 1

    print(f"\nFound solution with {best_conflict_count} conflicts.")
    final_conflicts, final_conflict_count = count_conflicts(best_board, grid_size)
    return best_board, final_conflicts, final_conflict_count


def hill_climbing_column_mix(board, original_cells, grid_size, gui_callback=None, max_iter=10000, restarts=3):
    best_board = None
    best_conflict_cells = set()
    best_conflict_count = float('inf')
    restart_num = 0

    while restart_num < restarts:
        print(f"\n[Restart {restart_num + 1}/{restarts}] Starting new attempt...")
        current_board = generate_initial_state(board, original_cells, grid_size)
        current_conflict_cells, current_conflict_count = count_conflicts(current_board, grid_size)

        for _ in range(max_iter):
            if gui_callback:
                event = gui_callback(current_board.copy(), conflicts=current_conflict_cells)
                if event == 'RESTART':
                    print("Manual restart triggered.")
                    break
                elif event:
                    pygame.quit()
                    sys.exit()
                time.sleep(0.05)

            col = random.randint(0, grid_size - 1)
            mutable_rows = [i for i in range(grid_size)
                            if (i, col) not in original_cells and current_board[i][col] != 0]

            if len(mutable_rows) < 2:
                continue

            values = [current_board[i][col] for i in mutable_rows]
            random.shuffle(values)

            new_board = current_board.copy()
            for idx, i in enumerate(mutable_rows):
                new_board[i][col] = values[idx]

            new_conflict_cells, new_conflict_count = count_conflicts(new_board, grid_size)

            if new_conflict_count < current_conflict_count:
                current_board = new_board
                current_conflict_cells = new_conflict_cells
                current_conflict_count = new_conflict_count

            if current_conflict_count == 0:
                print("Found perfect solution!")
                break

        if current_conflict_count < best_conflict_count:
            best_board = current_board.copy()
            best_conflict_cells = current_conflict_cells
            best_conflict_count = current_conflict_count

        restart_num += 1

    print(f"\nFound solution with {best_conflict_count} conflicts.")
    return best_board, best_conflict_cells, best_conflict_count


def hill_climbing_box_swap(board, original_cells, grid_size, gui_callback=None, max_iter=10000, restarts=3):
    best_board = None
    best_conflict_cells = set()
    best_conflict_count = float('inf')
    box_size = int(math.sqrt(grid_size))
    restart_num = 0

    while restart_num < restarts:
        print(f"\n[Restart {restart_num + 1}/{restarts}] Starting new attempt...")
        current_board = generate_initial_state(board, original_cells, grid_size)
        current_conflict_cells, current_conflict_count = count_conflicts(current_board, grid_size)

        iterations_without_improvement = 0

        for iteration in range(max_iter):
            if gui_callback:
                event = gui_callback(current_board.copy(), conflicts=current_conflict_cells)
                if event == 'RESTART':
                    print("Manual restart triggered.")
                    break
                elif event:
                    pygame.quit()
                    sys.exit()
                time.sleep(0.05)

            box_conflicts = {}
            for box_row in range(0, grid_size, box_size):
                for box_col in range(0, grid_size, box_size):
                    box_cells = [(i, j) for i in range(box_row, box_row + box_size)
                                 for j in range(box_col, box_col + box_size)]
                    conflict_count_in_box = sum(1 for cell in box_cells if cell in current_conflict_cells)
                    box_conflicts[(box_row, box_col)] = conflict_count_in_box

            total_conflicts = sum(box_conflicts.values()) + len(box_conflicts)
            if total_conflicts == 0:
                box_r, box_c = random.choice(list(box_conflicts.keys()))
            else:
                boxes = list(box_conflicts.keys())
                weights = [box_conflicts[box] + 1 for box in boxes]
                box_r, box_c = random.choices(boxes, weights=weights, k=1)[0]

            box_cells = [(i, j) for i in range(box_r, box_r + box_size)
                         for j in range(box_c, box_c + box_size)
                         if (i, j) not in original_cells]

            if len(box_cells) < 2:
                continue

            improved = False
            for _ in range(min(box_size, len(box_cells) // 2)):
                a, b = random.sample(box_cells, 2)
                if (
                        a not in current_conflict_cells and b not in current_conflict_cells) and iterations_without_improvement < 100:
                    continue

                current_board[a], current_board[b] = current_board[b], current_board[a]
                new_conflict_cells, new_conflict_count = count_conflicts(current_board, grid_size)

                if new_conflict_count < current_conflict_count:
                    current_conflict_cells = new_conflict_cells
                    current_conflict_count = new_conflict_count
                    improved = True
                    iterations_without_improvement = 0
                    break
                else:
                    current_board[a], current_board[b] = current_board[b], current_board[a]

            if not improved:
                iterations_without_improvement += 1

            if iterations_without_improvement > 200:
                shuffle_box_r = random.randint(0, grid_size // box_size - 1) * box_size
                shuffle_box_c = random.randint(0, grid_size // box_size - 1) * box_size

                shuffle_cells = [(i, j) for i in range(shuffle_box_r, shuffle_box_r + box_size)
                                 for j in range(shuffle_box_c, shuffle_box_c + box_size)
                                 if (i, j) not in original_cells]

                if len(shuffle_cells) > 1:
                    values = [current_board[i][j] for i, j in shuffle_cells]
                    random.shuffle(values)
                    for idx, (i, j) in enumerate(shuffle_cells):
                        current_board[i][j] = values[idx]

                    new_conflict_cells, new_conflict_count = count_conflicts(current_board, grid_size)
                    current_conflict_cells = new_conflict_cells
                    current_conflict_count = new_conflict_count
                    iterations_without_improvement = 0

            if current_conflict_count == 0:
                print("Found perfect solution!")
                break

        if current_conflict_count < best_conflict_count:
            best_board = current_board.copy()
            best_conflict_cells = current_conflict_cells
            best_conflict_count = current_conflict_count

        restart_num += 1

    print(f"\nFound solution with {best_conflict_count} conflicts.")
    return best_board, best_conflict_cells, best_conflict_count


def find_empty_location(board, grid_size):
    for i in range(grid_size):
        for j in range(grid_size):
            if board[i][j] == 0:
                return (i, j)
    return None


def backtracking_solver(board, original_cells, grid_size):
    board_copy = np.copy(board)
    box_size = int(math.sqrt(grid_size))
    empty_cells = [(i, j) for i in range(grid_size) for j in range(grid_size)
                   if board_copy[i, j] == 0 and (i, j) not in original_cells]

    def backtrack(index):
        if index == len(empty_cells):
            return True

        row, col = empty_cells[index]

        for num in range(1, grid_size + 1):
            if is_valid(board_copy, row, col, num, box_size):
                board_copy[row, col] = num
                if backtrack(index + 1):
                    return True
                board_copy[row, col] = 0

        return False

    if backtrack(0):
        return board_copy
    return None





