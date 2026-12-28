def generate_range(start, stop, step):
    res = []
    while (start <= stop):
            res.append(start)
            start += step
    return res
print(generate_range(1, 10, 1))