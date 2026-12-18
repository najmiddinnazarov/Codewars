def square_sum(numbers):
    sum = 0
    for num in numbers:
        sum += num * num
    return sum
print(square_sum([1,2]))