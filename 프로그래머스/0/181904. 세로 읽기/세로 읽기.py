def solution(my_string, m, c):
    table = []
    index = 0

    while index < len(my_string):
        table.append(list(my_string[index:index + m]))
        index += m

    answer = []

    for row in table:
        if len(row) >= c:
            answer.append(row[c - 1])

    return "".join(answer)