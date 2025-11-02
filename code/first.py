def print_even_numbers(n):
    number = 2
    while number <= n:
        if number % 2 == 0:
            print(number)
        number += 2


def print_even_numbers_v2(n):
    for i in range(0, n + 1):
        if i % 2 == 0:
            print(i)


print_even_numbers(20)
print_even_numbers_v2(20)
