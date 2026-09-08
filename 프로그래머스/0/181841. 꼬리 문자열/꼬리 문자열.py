def solution(str_list, ex):
    chr=''
    for i in range(len(str_list)):
        if ex not in str_list[i]:
            chr+=str_list[i]
    return chr