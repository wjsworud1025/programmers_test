def solution(myStr):
    answer = []
    word = ""
    for i in myStr:
        if i in "abc":
            if word:
                answer.append(word)
                word = ""
        else:
            word += i
    if word:
        answer.append(word)
    if not answer:
        return ["EMPTY"]
    return answer