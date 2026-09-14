def solution(order):
    # americano in order = 4500 / latte in order = 5000
    answer = 0
    for o in order:
        if 'americano' in o:
            answer+=4500
        elif 'latte' in o:
            answer+=5000
        else:
            answer+=4500
    return answer