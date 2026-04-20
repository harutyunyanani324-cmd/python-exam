def get_numbers(numbers):
    e_numbers = []
    for num in numbers:
        if num % 2 == 0:
            e_numbers.append(num)
    return e_numbers

print(get_numbers([1,2,3,4,5,6]))