# Q1. Breadth First Search for 8 Puzzle

from collections import deque

def get_moves(state):
    moves = []
    pos = state.index(0)
    row, col = divmod(pos, 3)

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dr, dc in directions:
        r, c = row + dr, col + dc

        if 0 <= r < 3 and 0 <= c < 3:
            new_pos = r * 3 + c
            new_state = list(state)

            new_state[pos], new_state[new_pos] = \
                new_state[new_pos], new_state[pos]

            moves.append(tuple(new_state))

    return moves


def bfs(start, goal):
    queue = deque([start])
    parent = {start: None}

    while queue:
        current = queue.popleft()

        if current == goal:
            path = []

            while current is not None:
                path.append(current)
                current = parent[current]

            return path[::-1]

        for next_state in get_moves(current):
            if next_state not in parent:
                parent[next_state] = current
                queue.append(next_state)

    return None


def display(state):
    for i in range(0, 9, 3):
        print(state[i:i + 3])
    print()


start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

solution = bfs(start, goal)

if solution:
    print("Solution using BFS:")
    for state in solution:
        display(state)
else:
    print("No solution found")
