def reverse_seq(n):
    res = []
    while n > 0:
        res.append(n)
        n -= 1
    return res
print(reverse_seq(5))