data = [3, 5, 4, 7, 8, 9, 23, 12, 2, 1]


def linear_search(data, target):
    for i in range(len(data)):
        print("Step", i + 1)
        if data[i] == target:
            print("Array Length: ", len(data))
            print("Target number", target, "is at index", i)
            return i


linear_search(data, 1)
