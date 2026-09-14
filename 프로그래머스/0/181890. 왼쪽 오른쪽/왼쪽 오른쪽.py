def solution(str_list):
    for index, value in enumerate(str_list):
        if value == 'l':
            return str_list[:index]
        elif value == 'r':
            return str_list[index + 1:]
    return []