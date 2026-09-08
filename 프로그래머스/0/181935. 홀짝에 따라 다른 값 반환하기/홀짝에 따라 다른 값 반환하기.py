def solution(n):
    odd = sum(i for i in range(1, n + 1) if i % 2 == 1)
    even = sum(i * i for i in range(1, n + 1) if i % 2 == 0)
    return odd if n % 2 == 1 else even