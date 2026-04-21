import random
import matplotlib.pyplot as plt

def random_numbers(count, low=0, high=100):
    return [random.randint(low, high) for _ in range(count)]


def bubble_sort(values):
    values = values.copy
    numbers = len(values)

    plt.ion()
    plt.show()

    for i in range(numbers):
        for j in range(0, numbers - i - 1):
            index_highlight1 = j
            index_highlight2 = j + 1
            colors = ["steelblue"] * len(values)
            colors[index_highlight1] = "tomato"
            colors[index_highlight2] = "tomato"
            plt.clf()
            plt.bar(range(len(values)), values, color=colors)
            plt.title("Bubble Sort")
            plt.pause(0.1)

            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]

    plt.ioff()
    plt.show()

    return values


def main():
    values = random_numbers(20)
    sorted_val = bubble_sort(values)

    print(f"Původní: {values}")
    print(f"Seřazený: {sorted_val}")


if __name__ == "__main__":
    main()
