def solution(a, b):
    length = len(a) > len(b)
    if (length):
        return b + a + b;
    else:
        return a + b + a
print(solution('13', '200'))