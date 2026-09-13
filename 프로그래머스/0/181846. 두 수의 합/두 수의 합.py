def solution(a, b):
    answer = []
    carry = 0

    a = a[::-1]
    b = b[::-1]

    for i in range(max(len(a), len(b))):
        x = int(a[i]) if i < len(a) else 0
        y = int(b[i]) if i < len(b) else 0

        num = x + y + carry

        answer.append(str(num % 10))
        carry = num // 10

    if carry:
        answer.append("1")

    return ''.join(answer[::-1])