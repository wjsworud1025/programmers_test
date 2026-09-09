def solution(myString):
    result = []
    for i in myString.split("x"):
        if i!='':
            result.append(i)
    a = sorted(result, reverse=False)
    return a