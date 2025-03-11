import heapq
import sys
import time
import random
from collections import deque


def load_maze(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()

    maze = [list(line.rstrip()) for line in lines if 'start' not in line and 'end' not in line]
    start, end = None, None

    for line in lines:
        if 'start' in line:
            line = line.replace(',', '')
            start = tuple(int(x) for x in line.split()[1:])
        elif 'end' in line:
            line = line.replace(',', '')
            end = tuple(int(x) for x in line.split()[1:])

    return maze, start, end


def print_maze(maze):
    for row in maze:
        print("".join(row))
    print()


def is_in_bounds(maze, x, y):
    return 0 <= x < len(maze[0]) and 0 <= y < len(maze)


def neighbors(maze, pos):
    x, y = pos
    res = []
    for n_x, n_y in [(x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y)]:
        if maze[n_y][n_x] == ' ' and is_in_bounds(maze, n_x, n_y):
            res.append((n_x, n_y))
    return res


def reconstruct_path(came_from, start, end):
    path = []
    current = end
    while current != start:
        path.append(current)
        current = came_from[current]
    path.reverse()
    return path


def visualize_search(maze, path, expanded, start, end):
    vis_maze = [row[:] for row in maze]
    for x, y in expanded:
        if vis_maze[y][x] == ' ':
            vis_maze[y][x] = '#'
    for x, y in path:
        vis_maze[y][x] = 'o'
    vis_maze[start[1]][start[0]] = 'S'
    vis_maze[end[1]][end[0]] = 'E'
    print_maze(vis_maze)


def visualize_iteration(maze, expanded, start, end):
    vis_maze = [row[:] for row in maze]
    for x, y in expanded:
        if vis_maze[y][x] == ' ':
            vis_maze[y][x] = '#'
    vis_maze[start[1]][start[0]] = 'S'
    vis_maze[end[1]][end[0]] = 'E'
    print_maze(vis_maze)
    time.sleep(0.2)


def mark_path(maze, path):
    for x, y in path:
        if maze[y][x] == ' ':
            maze[y][x] = 'o'


def dfs(maze, start, end, step_by_step=False):
    stack, expanded, came_from = [start], set(), {}

    while stack:
        current = stack.pop()
        if current in expanded:
            continue
        expanded.add(current)

        if step_by_step:
            visualize_iteration(maze, expanded, start, end)

        if current == end:
            path = reconstruct_path(came_from, start, end)
            mark_path(maze, path)
            visualize_search(maze, path, expanded, start, end)
            return len(expanded), len(path)

        for move in neighbors(maze, current):
            if move not in expanded:
                came_from[move] = current
                stack.append(move)

    return 0, 0


def random_search(maze, start, end, step_by_step=False):
    queue = [start]
    expanded, came_from = set([start]), {}

    while queue:
        current = random.choice(queue)
        queue.remove(current)
        expanded.add(current)

        if step_by_step:
            visualize_iteration(maze, expanded, start, end)

        if current == end:
            path = reconstruct_path(came_from, start, end)
            mark_path(maze, path)
            visualize_search(maze, path, expanded, start, end)
            return len(expanded), len(path)

        for move in neighbors(maze, current):
            if move not in expanded and move not in queue:
                came_from[move] = current
                queue.append(move)

    return 0, 0


def bfs(maze, start, end, step_by_step=False):
    queue = deque([start])
    expanded, came_from = set([start]), {}

    while queue:
        current = queue.popleft()
        if step_by_step:
            visualize_iteration(maze, expanded, start, end)

        if current == end:
            path = reconstruct_path(came_from, start, end)
            mark_path(maze, path)
            visualize_search(maze, path, expanded, start, end)
            return len(expanded), len(path)

        for move in neighbors(maze, current):
            if move not in expanded:
                came_from[move] = current
                expanded.add(move)
                queue.append(move)

    return 0, 0


def manhattan_distance(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def greedy_search(maze, start, end, step_by_step=False):
    priority_queue = [(manhattan_distance(start, end), start)]
    came_from = {}
    expanded = set()

    while priority_queue:
        _, current = heapq.heappop(priority_queue)

        if current in expanded:
            continue

        expanded.add(current)

        if step_by_step:
            visualize_iteration(maze, expanded, start, end)

        if current == end:
            path = reconstruct_path(came_from, start, end)
            mark_path(maze, path)
            visualize_search(maze, path, expanded, start, end)
            return len(expanded), len(path)

        for neighbor in neighbors(maze, current):
            if neighbor not in expanded:
                came_from[neighbor] = current
                heapq.heappush(priority_queue, (manhattan_distance(neighbor, end), neighbor))

    return 0, 0


def a_star_search(maze, start, end, step_by_step=False):
    start_node = {
        "position": start,
        "g": 0,
        "h": manhattan_distance(start, end),
        "path": [start]
    }

    open_list = [(start_node["g"] + start_node["h"], start)]
    open_dict = {start: start_node}
    visited = set()
    expanded = 0

    while open_list:
        _, current_pos = heapq.heappop(open_list)
        current_node = open_dict[current_pos]

        if current_pos in visited:
            continue

        visited.add(current_pos)
        expanded += 1

        if step_by_step:
            visualize_iteration(maze, visited, start, end)

        if current_pos == end:
            mark_path(maze, current_node["path"])
            visualize_search(maze, current_node["path"], visited, start, end)
            return expanded, len(current_node["path"]) - 1

        for neighbor in neighbors(maze, current_pos):
            if neighbor in visited:
                continue

            tentative_g = current_node["g"] + 1

            if neighbor not in open_dict or tentative_g < open_dict[neighbor]["g"]:
                neighbor_node = {
                    "position": neighbor,
                    "g": tentative_g,
                    "h": manhattan_distance(neighbor, end),
                    "path": current_node["path"] + [neighbor]
                }
                heapq.heappush(open_list, (neighbor_node["g"] + neighbor_node["h"], neighbor))
                open_dict[neighbor] = neighbor_node

    return 0, 0


def main():
    if len(sys.argv) < 3:
        print("Usage: python3 main.py <maze_file> <algorithm> [--step]")
        return

    filename, algorithm = sys.argv[1], sys.argv[2]
    step_by_step = "--step" in sys.argv

    maze, start, end = load_maze(filename)

    print("Initial Maze:")
    print_maze(maze)

    if algorithm == "bfs":
        nodes, path_length = bfs(maze, start, end, step_by_step)
    elif algorithm == "dfs":
        nodes, path_length = dfs(maze, start, end, step_by_step)
    elif algorithm == "random":
        nodes, path_length = random_search(maze, start, end, step_by_step)
    elif algorithm == "greedy":
        nodes, path_length = greedy_search(maze, start, end, step_by_step)
    elif algorithm == "a_star":
        nodes, path_length = a_star_search(maze, start, end, step_by_step)

    else:
        print("Unknown algorithm!")
        return

    print(f"{algorithm.upper()} found a path of length {path_length}.")
    print(f"Nodes expanded: {nodes}")


if __name__ == "__main__":
    # debugging:
    # main("dataset/4.txt", "bfs")

    main()
