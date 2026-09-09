def solution(arr):
    for index, value in enumerate(arr):
        if value >= 50 and value%2==0:
            arr[index] = value / 2
        elif value < 50 and value%2==1:
            arr[index] = value * 2
        else:
            arr[index] = value
    return arr