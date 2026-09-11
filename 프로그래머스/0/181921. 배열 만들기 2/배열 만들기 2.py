def solution(l, r):
    answer = []
    max = len(str(r))
    # 시작 숫자
    b = ["5"]
    # r 자릿수 까지 0,5로 만들어진 넘버 리스트
    for _ in range(max):
        b2 = []
    # 5로 시작하는 5~
        for number in b:
    # 정수 전환
            num = int(number)
    # 범위 조건에 맞는 값만 선정
            if l <= num <= r:
    # 확정 값을 answer에 추가
                answer.append(num)
    # 0이나 5를 더하여 후보 값을 b2에 추가
            b2.append(number + "0")
            b2.append(number + "5")
        b = b2
    # 오름차순으로 소팅
    answer.sort()
    # 값이 없을 경우의 if문 실행
    if len(answer) == 0:
        return [-1]
    # 최종 리턴값 출력
    return answer