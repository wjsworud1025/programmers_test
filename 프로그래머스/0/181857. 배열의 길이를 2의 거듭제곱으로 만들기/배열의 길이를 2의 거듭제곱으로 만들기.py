def solution(arr):
    l=1
    while l < len(arr):
        l*=2
    while len(arr) < l:
        arr.append(0)
    return arr