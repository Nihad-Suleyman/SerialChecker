import sys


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


if __name__ == '__main__':
    main()