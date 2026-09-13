def solution(a, d, included):
    l1=[]
    for index, value in enumerate(included):
        if value==True:
            l1.append(a+d*index)
    return sum(l1)