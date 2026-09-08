def solution(num_list):
    ml=1
    qu=0
    for i in num_list:
        ml*=i
    for j in num_list:
        qu+=j
    return 1 if ml < qu ** 2 else 0
