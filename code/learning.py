data = [34, 55, 23, 355, 98, 12, 64, 7]


def find_max(nums):
    max_value = float("-inf")

    for num in nums:
        if num > max_value:
            max_value = num
    return max_value


def find_min(nums):
    min_value = nums[0]
    for num in nums:
        if num < min_value:
            min_value = num
    return min_value


print(find_min(data))
print(find_max(data))
