def sum_digits(n: int) -> int:
    n = abs(n)
    total = 0
    if n == 0:
        return total
    while n > 0:
        total += n % 10
        n //= 10
    return total
print(sum_digits(-99))