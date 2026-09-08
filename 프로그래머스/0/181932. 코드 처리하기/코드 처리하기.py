def solution(code):
    mode = 0
    ret = ""
    for i, j in enumerate(code):
        if j == "1":
            mode = 1 - mode
        elif i % 2 == mode:
            ret += j
    return ret or "EMPTY"