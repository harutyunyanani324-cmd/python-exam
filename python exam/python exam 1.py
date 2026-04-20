#xndir 1
def get_numbers(numbers):
    e_numbers = []
    for num in numbers:
        if num % 2 == 0:
            e_numbers.append(num)
    return e_numbers

print(get_numbers([1,2,3,4,5,6]))

#xndir 2
def sort_dict_values(d):
    sorted_dict = dict(sorted(d.items(),key = lambda item:
                              item[1]))
    return sorted_dict

data = {"a":5, "b":2, "c":8, "d":1}
print(sort_dict_values(data))
