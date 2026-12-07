def to_alternating_case(string):
    res = ""
    for letter in string:
        if (letter == letter.upper()):
            res += letter.lower()
        else:
            res += letter.upper()
    return res
print(to_alternating_case("hello world"))