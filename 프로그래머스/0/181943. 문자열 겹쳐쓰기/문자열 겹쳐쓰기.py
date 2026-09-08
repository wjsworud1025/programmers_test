def solution(my_string, overwrite_string, s):
    left = my_string[:s]
    right = my_string[s + len(overwrite_string):]
    return left + overwrite_string + right