def solution(my_string):
    l1=[]
    for i in range(len(my_string)):
        l1.append(my_string[len(my_string) - i - 1:])
    return sorted(l1, reverse=False)