def solution(picture, k):
    answer = []
    for i in picture:
        result = ""
        for word in i:
            result += word * k
        for _ in range(k):
            answer.append(result)
    return answer