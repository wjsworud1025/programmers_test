def solution(n, control):
    key = {"w": 1, "s": -1, "d": 10, "a": -10}
    for i in list(control):
        n += key[i]
    return n
