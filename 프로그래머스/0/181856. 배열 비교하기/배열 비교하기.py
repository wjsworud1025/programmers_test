def solution(arr1, arr2):
    v1=(len(arr1),sum(arr1))
    v2=(len(arr2),sum(arr2))
    return (v1>v2)-(v1<v2)