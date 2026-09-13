def solution(arr, queries):
    answer = []
    for s, e, k in queries:
        result = [x for x in arr[s:e+1] if x > k]
        answer.append(min(result) if result else -1)
    return answer