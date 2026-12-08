def eval_expr(s):
    stack = []
    for word in s.split():
        if word == "+":
            b = stack.pop()
            a = stack.pop()
            stack.append(a + b)
        elif word == "-":
            b = stack.pop()
            a = stack.pop()
            stack.append(a - b)
        elif word == "*":
            b = stack.pop()
            a = stack.pop()
            stack.append(a * b)
        elif word == "/":
            b = stack.pop()
            a = stack.pop()
            stack.append(a // b)
        else:
            stack.append(int(word))
    return stack.pop()
