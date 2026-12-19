import math

def square_or_square_root(arr):
    res = []
    for num in arr:
        root = math.isqrt(num)
        if (root * root == num):
            res.append(root)
        else:
            res.append(num * num)
    return res
print(square_or_square_root([4, 3, 9, 7, 2, 1 ]))