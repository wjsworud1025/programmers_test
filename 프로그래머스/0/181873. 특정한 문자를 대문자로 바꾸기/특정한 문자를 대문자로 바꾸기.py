def solution(my_string, alp):
    chr=''
    for i in range(len(my_string)):
        if alp == my_string[i]:
           chr+=my_string[i].upper()
        else:
            chr+=my_string[i]
    return chr