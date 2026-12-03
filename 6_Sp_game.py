# Q6. Single Player Game using Heuristic Function
# Heuristic used: Manhattan Distance

def heuristic(state, goal):
    distance = 0

    for i in range(9):
        if state[i] != 0:
            goal_pos = goal.index(state[i])

            r1, c1 = divmod(i, 3)
            r2, c2 = divmod(goal_pos, 3)

            distance += abs(r1 - r2) + abs(c1 - c2)

    return distance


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

current = start

print("Solution using Heuristic:")

while current != goal:
    display(current)

    next_states = get_moves(current)
    current = min(next_states,
                  key=lambda state: heuristic(state, goal))

display(goal)
