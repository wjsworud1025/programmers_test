def solution(n, k):
    answer = []
    for i in range(n//k+1):
        if i!=0:
            answer.append(i*k)
    return answer