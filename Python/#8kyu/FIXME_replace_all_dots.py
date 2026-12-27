import re
def replace_dots(s):
    res = ""
    for char in s:
        if (char == "."):
            res += "-"
        else:
            res += char
    return res
print(replace_dots("one.two.three"))