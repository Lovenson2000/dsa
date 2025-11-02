data = [3, 5, 4, 7, 8, 9, 23, 12, 2, 6, 1]
data.sort()


def binary_search(data, target):
    high = len(data) - 1
    low = 0
    steps = 0

    while low <= high:
        steps += 1
        mid = low + (high - low) // 2

        if data[mid] == target:
            print(f"Target {target} found at index {mid} after {steps} steps.")
            return data[mid]
        elif data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    print(f"Target {target} not found after {steps} steps.")
    return -1


binary_search(data, 23)
