def solution(myString):
    l=list(myString.split('x'))
    r=[]
    for i in l:
        r.append(len(i))
    return r