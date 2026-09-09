def solution(my_string, index_list):
    my_string=list(my_string)
    answer=''
    for i in index_list:
        answer+=my_string[i]
    return answer