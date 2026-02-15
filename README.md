# Artificial Intelligence & Search Algorithms

This repository contains three projects.


## 1. Maze Pathfinding (Systematic Search)

**Description:**
I implemented and compared five different search strategies to solve pathfinding problems within grid-based mazes. The project focuses on the efficiency and behavior of systematic versus heuristic-based search methods.

**Key Features:**

* **Search Algorithms:** Implementation of **Random Search**, **DFS**, **BFS**, **Greedy Search**, and the **A* Algorithm** (using an admissible heuristic to ensure the shortest path).
* **State-Space Encoding:** Designed a system to load mazes from text files and represent movements and obstacles within a coordinate system.
* **Visualization:** Created a step-by-step visualizer that highlights expanded nodes in real-time and renders the final path found.
* **Performance Metrics:** The program outputs the total path length and the number of visited nodes to allow for direct performance comparison between methods.


## 2. Genetic Algorithm for the Traveling Salesperson Problem (TSP)

**Description:**
I developed an evolutionary solver to find the optimal route for the Symmetric Traveling Salesperson Problem (TSP). This project utilizes non-systematic state-space search through natural selection principles.

**Key Features:**

* **Evolutionary Pipeline:** Implementation of a full Genetic Algorithm (GA) cycle, including population initialization, selection, crossover, and mutation.
* **Genetic Operators:** Designed specific crossover and mutation operators tailored for permutation-based problems to explore the search space effectively.
* **Constraint Management:** Integrated repair operators to ensure that every city is visited exactly once, maintaining valid tours throughout the evolution.
* **Optimization:** Configurable parameters for population size and mutation rates to minimize total travel distance across various city datasets.



## 3. Sudoku Solver: Hill Climbing & Backtracking

**Description:**
I designed and implemented a solver for classic 9x9 and extended 16x16 Sudoku puzzles. I formulated the task as a local search problem using the **Hill Climbing** algorithm and used **Backtracking** as a reference to verify solution accuracy.

**Key Features:**

* **Hill Climbing Strategies:** I developed three distinct local search moves that maintain row validity (each number 1–9 appearing exactly once per row) while optimizing for columns and boxes:
* **Row Swap:** Swapping two non-fixed values within a single row.
* **Column Mix:** Completely reshuffling non-fixed values within a selected column.
* **Box Swap:** Swapping values within the 3x3 (or 4x4) subgrids.


* **Local Maxima Handling:** To prevent the algorithm from getting stuck, I implemented an **automatic restart** system. If no improvement is made after 1,000 iterations, the solver generates a new starting candidate.
* **User Interface:** I used the **Pygame** library to visualize the solving process, showing the real-time reduction in conflicts as the algorithm moves toward the solution.
* **Performance Insights:** My tests showed that while Hill Climbing is highly efficient for puzzles with few empty cells, the random restart mechanism is essential for solving more complex grids with higher "emptiness" levels.

