import sys
from collections import deque

def main():
    operations = []
    transaction_count = 0

    for line in sys.stdin:
        line = line.strip()

        if not line:
            continue

        if line == 'T':
            transaction_count += 1
        else:
            time, instruction = line.split(',', 1)
            action, item = instruction.split('(', 1)

            operations.append((
                int(time),
                transaction_count - 1,
                action.strip(),
                item.strip().rstrip(')').strip()
            ))

    operations.sort(key=lambda op: op[0])
    graph = [set() for _ in range(transaction_count)]
    indegree = [0] * transaction_count

    for i, (_, t1, action1, item1) in enumerate(operations):
        for j in range(i + 1, len(operations)):
            _, t2, action2, item2 = operations[j]

            if t1 != t2 and item1 == item2:
                if action1 == 'WRITE' or action2 == 'WRITE':
                    if t2 not in graph[t1]:
                        graph[t1].add(t2)
                        indegree[t2] += 1

    queue = deque(
        t for t in range(transaction_count)
        if indegree[t] == 0
    )

    processed = 0

    while queue:
        t = queue.popleft()
        processed += 1

        for neighbor in graph[t]:
            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                queue.append(neighbor)

    print(int(processed == transaction_count))

if __name__ == '__main__':
    main()