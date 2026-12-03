def multi_table(number):
    result = ""
    for i in range(1,11):
        multp = i * number
        result += "{} * {} = {}".format(i, number, multp) + "\n"
    return result.strip()
print(multi_table(5))