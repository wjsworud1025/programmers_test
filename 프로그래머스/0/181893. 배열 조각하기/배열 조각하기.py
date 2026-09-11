def solution(arr, query):
    for index, value in enumerate(query):
        if index%2==0:
            arr=arr[:value+1]
        else:
            arr=arr[value:]
    return arr