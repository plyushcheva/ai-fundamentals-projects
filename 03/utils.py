import numpy as np
from collections import defaultdict
import math


def load_sudoku(filename):
    board = []
    original_cells = set()
    with open(filename, 'r') as f:
        for i, line in enumerate(f):
            row = []
            for j, ch in enumerate(line.strip()):
                if ch.isdigit() or (len(ch) == 1 and 'A' <= ch <= 'Z'):
                    val = int(ch) if ch.isdigit() else ord(ch) - ord('A') + 10
                    row.append(val)
                    original_cells.add((i, j))
                else:
                    row.append(0)
            board.append(row)

    grid_size = len(board)
    return np.array(board), original_cells, grid_size


def print_grid(board, grid_size):
    box_size = int(math.sqrt(grid_size))
    print("\n" + "-" * (grid_size * 3 + box_size + 1))

    for i in range(grid_size):
        row_str = "| "
        for j in range(grid_size):
            val = board[i][j]
            cell_str = " . " if val == 0 else f" {val} " if val <= 9 else f" {chr(ord('A') + val - 10)} "
            row_str += cell_str
            if (j + 1) % box_size == 0 and j < grid_size - 1:
                row_str += "| "
        row_str += "|"
        print(row_str)

        if (i + 1) % box_size == 0 and i < grid_size - 1:
            print("|" + "-" * (grid_size * 3 + box_size + 2) + "|")

    print("-" * (grid_size * 3 + box_size + 1))


def count_conflicts(grid, grid_size):
    conflicts = set()
    conflict_count = 0
    box_size = int(math.sqrt(grid_size))

    for i in range(grid_size):
        row = grid[i, :]
        seen = defaultdict(list)
        for j, num in enumerate(row):
            if num != 0:
                seen[num].append(j)
        for num, cols in seen.items():
            if len(cols) > 1:
                conflict_count += len(cols) - 1
                for j in cols:
                    conflicts.add((i, j))

    for j in range(grid_size):
        col = grid[:, j]
        seen = defaultdict(list)
        for i, num in enumerate(col):
            if num != 0:
                seen[num].append(i)
        for num, rows in seen.items():
            if len(rows) > 1:
                conflict_count += len(rows) - 1
                for i in rows:
                    conflicts.add((i, j))

    for box_row in range(0, grid_size, box_size):
        for box_col in range(0, grid_size, box_size):
            box = grid[box_row:box_row + box_size, box_col:box_col + box_size]
            seen = defaultdict(list)
            for i in range(box_size):
                for j in range(box_size):
                    num = box[i][j]
                    r, c = box_row + i, box_col + j
                    if num != 0:
                        seen[num].append((r, c))
            for num, cells in seen.items():
                if len(cells) > 1:
                    conflict_count += len(cells) - 1
                    for cell in cells:
                        conflicts.add(cell)

    return conflicts, conflict_count


def is_valid(board, row, col, num, box_size):
    if num in board[row]:
        return False

    if num in board[:, col]:
        return False

    box_row = (row // box_size) * box_size
    box_col = (col // box_size) * box_size
    return not np.any(board[box_row:box_row + box_size, box_col:box_col + box_size] == num)