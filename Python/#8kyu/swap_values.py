def swap_values(pair: list) -> None: 
    temp = pair[0]
    pair[0] = pair[1]
    pair[1] = temp
print(swap_values([1, 2]))