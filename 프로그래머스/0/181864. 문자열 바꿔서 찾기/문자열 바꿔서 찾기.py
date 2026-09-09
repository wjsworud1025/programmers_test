def solution(myString, pat):
    return int(pat in myString.replace('B', 'C').replace('A', 'B').replace('C','A'))