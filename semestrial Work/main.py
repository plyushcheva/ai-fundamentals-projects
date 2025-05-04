import sys
import time
from constants import *
from visualisation import draw_board
from visualisation import handle_events
from solvers import backtracking_solver
from solvers import hill_climbing_row_swap
from solvers import hill_climbing_column_mix
from solvers import hill_climbing_box_swap
from utils import load_sudoku
from utils import print_grid

import pygame
import math


def main(algo, filename):
    pygame.init()
    board, original_cells, grid_size = load_sudoku(filename)
    box_size = int(math.sqrt(grid_size))

    if box_size * box_size != grid_size:
        print(f"Error: Grid size {grid_size} is not a perfect square")
        return

    window_size = min(grid_size * CELL_SIZE, MAX_WINDOW_SIZE)
    screen = pygame.display.set_mode((window_size, window_size))
    pygame.display.set_caption(f"Sudoku Solver ({grid_size}x{grid_size}) - {algo}")

    print(f"\nSolving {grid_size}x{grid_size} Sudoku using {algo} algorithm...")

    def gui_callback(updated_board, **kwargs):
        draw_board(screen, updated_board, original_cells, grid_size, **kwargs)
        result = handle_events()
        if result == 'RESTART':
            return 'RESTART'
        elif result is True:
            return 'QUIT'

    draw_board(screen, board, original_cells, grid_size)
    pygame.time.delay(1000)

    conflicts = set()
    conflict_count = 0

    if algo == "backtracking":
        solved_board = backtracking_solver(board, original_cells, grid_size)
        if solved_board is not None:
            print("\nSolution found:")
            board = solved_board
        else:
            print("\nNo solution exists")
            return
    elif algo in ("hill_row_swap", "hill_column_mix", "hill_box_swap"):
            if algo == "hill_row_swap":
                result = hill_climbing_row_swap(board, original_cells, grid_size, gui_callback)
            elif algo == "hill_column_mix":
                result = hill_climbing_column_mix(board, original_cells, grid_size, gui_callback)
            elif algo == "hill_box_swap":
                result = hill_climbing_box_swap(board, original_cells, grid_size, gui_callback)

            if result == 'RESTART':
                main(algo, filename)
                sys.exit()
            board, conflicts, conflict_count = result

    else:
        print("Unknown algorithm:", algo)
        pygame.quit()
        return

    print("\nFinal grid:")
    print_grid(board, grid_size)

    if not conflicts:
        print("\nSudoku solved successfully!")
    else:
        print(f"\nFound solution with {conflict_count} conflicts.")

   
    draw_board(screen, board, original_cells, grid_size, conflicts=conflicts)

    running = True
    while running:
        running = not handle_events()
        time.sleep(0.1)
    pygame.quit()


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("\nUsage: python3 main.py <algorithm> <sudoku_file>")
        print("For example: python3 main.py hill_box_swap example2.txt")

        print("Algorithms: backtracking, hill_row_swap, hill_column_mix, hill_box_swap")
        sys.exit(1)
    main(sys.argv[1], sys.argv[2])
