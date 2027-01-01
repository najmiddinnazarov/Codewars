def eval_object(v):
    res = 0
    match v["operation"]:
        case "+":
            res = v["a"] + v["b"]
        case "-":
            res = v["a"] - v["b"]
        case "/":
            res = v["a"] / v["b"]
        case "*":
            res = v["a"] * v["b"]
        case "%":
            res = v["a"] % v["b"]
        case "**":
            res = v["a"] ** v["b"]
        case _:
            res = 1
    return res
print(eval_object({'a':1,'b':1,'operation':'+'}))