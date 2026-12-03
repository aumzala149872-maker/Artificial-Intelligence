# Q4. Depth First Search for Water Jug Problem

def dfs(capacity1, capacity2, target):
    stack = [(0, 0)]
    visited = set()
    parent = {(0, 0): None}

    while stack:
        a, b = stack.pop()

        if (a, b) in visited:
            continue

        visited.add((a, b))

        if a == target or b == target:
            path = []

            current = (a, b)

            while current is not None:
                path.append(current)
                current = parent[current]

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
                parent[state] = (a, b)
                stack.append(state)

    return None


solution = dfs(4, 3, 2)

print("Solution using DFS:")

for state in solution:
    print(state)
