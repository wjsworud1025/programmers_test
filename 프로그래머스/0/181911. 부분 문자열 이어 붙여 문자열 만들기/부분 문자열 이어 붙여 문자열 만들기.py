def solution(my_strings, parts):
    answer = ''
    for i in range(len(my_strings)):
        w1, w2 = parts[i]
        answer += my_strings[i][w1:w2 + 1]
    return answer