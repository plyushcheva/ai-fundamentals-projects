import pygame
import math
from constants import *
from utils import count_conflicts


def draw_board(screen, board, original_cells, grid_size, highlight=None, last_placed=None, failed=None, conflicts=None):
    screen.fill(WHITE)
    box_size = int(math.sqrt(grid_size))

    CELL_SIZE = min(MAX_WINDOW_SIZE // grid_size, 60)

    font_size = max(int(CELL_SIZE * 0.6), 12)
    font = pygame.font.SysFont("Arial", font_size, bold=True)

    for i in range(grid_size):
        for j in range(grid_size):
            val = board[i][j]
            rect = pygame.Rect(j * CELL_SIZE, i * CELL_SIZE, CELL_SIZE, CELL_SIZE)

            if highlight == (i, j):
                pygame.draw.rect(screen, LIGHT_BLUE, rect)
            elif failed == (i, j):
                pygame.draw.rect(screen, LIGHT_RED, rect)
            elif last_placed == (i, j):
                pygame.draw.rect(screen, GREEN, rect)
            elif conflicts and (i, j) in conflicts:
                pygame.draw.rect(screen, LIGHT_RED, rect)
            elif (i, j) in original_cells:
                pygame.draw.rect(screen, ORIGINAL_CELL_COLOR, rect)
            else:
                pygame.draw.rect(screen, WHITE, rect)

            pygame.draw.rect(screen, GREY, rect, 1)

            if val != 0:
                display_text = format_cell_value(val)
                if (i, j) in original_cells:
                    text = font.render(display_text, True, BLACK)
                else:
                    text = font.render(display_text, True, DARK_BLUE)
                screen.blit(text, text.get_rect(center=rect.center))

    for i in range(grid_size + 1):
        width = 3 if i % box_size == 0 else 1
        pygame.draw.line(screen, BLACK, (0, i * CELL_SIZE), (grid_size * CELL_SIZE, i * CELL_SIZE), width)
        pygame.draw.line(screen, BLACK, (i * CELL_SIZE, 0), (i * CELL_SIZE, grid_size * CELL_SIZE), width)

    small_font = pygame.font.SysFont("Arial", 16)
    instructions = small_font.render("Press ESC or Q to exit", True, BLACK)
    restart_instruction = small_font.render("Press R to restart", True, BLACK)

    if conflicts is not None:
        _, actual_conflicts = count_conflicts(board, grid_size)
        conflict_text = small_font.render(f"Conflicts: {actual_conflicts}", True, RED)
        conflict_pos = (10, grid_size * CELL_SIZE - 25)
        screen.blit(conflict_text, conflict_pos)
    else:
        conflict_pos = (10, grid_size * CELL_SIZE - 25)

    instructions_pos = (grid_size * CELL_SIZE - instructions.get_width() - 10, grid_size * CELL_SIZE - 25)
    screen.blit(instructions, instructions_pos)

    center_x = (conflict_pos[0] + instructions_pos[0]) // 2
    restart_pos = (center_x - restart_instruction.get_width() // 2, grid_size * CELL_SIZE - 25)
    screen.blit(restart_instruction, restart_pos)

    pygame.display.update()


def handle_events():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return True
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE or event.key == pygame.K_q:
                return True
            elif event.key == pygame.K_r:
                return 'RESTART'
    return False


def format_cell_value(val):
    if val == 0:
        return ""
    elif 1 <= val <= 9:
        return str(val)
    else:
        return chr(ord('A') + val - 10)
