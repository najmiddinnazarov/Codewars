def add_length(str_):
    arr = str_.split()
    res = []
    for i in arr:
        res.append('{} {}'.format(i, len(i)))
    return res
print(add_length('apple ban'))