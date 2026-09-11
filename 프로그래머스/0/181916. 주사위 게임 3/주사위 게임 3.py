def solution(a, b, c, d):
    dice=[a,b,c,d]
    dice_count={6:0,5:0,4:0,3:0,2:0,1:0}
    for i in dice:
        dice_count[i]+=1
    # 조건 1 : 4개 모두 같은 숫자
    for key, value in dice_count.items():
        if value == 4:
            p = key
            return 1111 * p
    # 조건 2 : 3개 같은 숫자 + 1개 다른 숫자
    p = 0
    q = 0
    for key, value in dice_count.items():
        if value == 3:
            p = key
        elif value == 1:
            q = key
    if p != 0:
        return (10 * p + q) ** 2
    # 조건 3 : 2개 + 2개
    num_22 = []
    for key, value in dice_count.items():
        if value == 2:
            num_22.append(key)
    if len(num_22) == 2:
        p = num_22[0]
        q = num_22[1]
        return (p + q) * abs(p - q)
    # 조건 4 : 2개 같은 숫자 + 서로 다른 숫자 2개
    num_1111 = []
    for key, value in dice_count.items():
        if value == 1:
            num_1111.append(key)
    if len(num_22) == 1:
        q = num_1111[0]
        r = num_1111[1]
        return q * r
    # 조건 5 : 4개 모두 다른 숫자
    return min(dice)