import random

def random_numbers(count, low=0, high=100):
    return [random.randint(low, high) for _ in range(count)]


def selection_sort(values):
    values = values.copy()
    n = len(values)

    for i in range(n):
        min_index = i

        for j in range(i + 1, n):
            if values[j] < values[min_index]:
                min_index = j

        values[i], values[min_index] = values[min_index], values[i]

    return values


def bubble_sort(values):
    values = values.copy()
    n = len(values)

    for i in range(n):
        for j in range(0, n - i - 1):
            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]

    return values


def main():
    values = random_numbers(20)
    sorted_val = bubble_sort(values)
    sorted_val2 = selection_sort(values)

    print(f"Původní: {values}")
    print(f"Seřazený: {sorted_val}")
    print(f"Seřazený 2: {sorted_val2}")


if __name__ == "__main__":
    main()
