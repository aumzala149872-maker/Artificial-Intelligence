# Q2. Breadth First Search for Water Jug Problem

from collections import deque

def bfs(capacity1, capacity2, target):
    start = (0, 0)
    queue = deque([start])
    visited = {start}
    parent = {start: None}

    while queue:
        a, b = queue.popleft()

        if a == target or b == target:
            path = []

            while (a, b) is not None:
                path.append((a, b))
                previous = parent[(a, b)]

                if previous is None:
                    break

                a, b = previous

            return path[::-1]

        states = [
            (capacity1, b),
            (a, capacity2),
            (0, b),
            (a, 0),
            (a - min(a, capacity2 - b),
             b + min(a, capacity2 - b)),
            (a + min(b, capacity1 - a),
             b - min(b, capacity1 - a))
        ]

        for state in states:
            if state not in visited:
                visited.add(state)
                parent[state] = (a, b)
                queue.append(state)

    return None


jug1 = 4
jug2 = 3
target = 2

solution = bfs(jug1, jug2, target)

print("Solution using BFS:")

for state in solution:
    print(state)
