def solution(num_list):
    for index, values in enumerate(num_list):
        if values < 0:
            return index
    return -1
