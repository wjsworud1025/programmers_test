# 2-2 SQL 문제 풀이

프로그래머스 풀이를 BaekjoonHub로 기록한 저장소입니다. SQL 풀이에서는 문제의 요구를 조인 조건, 집계 단위, 정렬 기준으로 옮기는 과정을 볼 수 있습니다.

## 대표 풀이 · 서울에 위치한 식당 목록 출력하기

서울에 있는 식당을 리뷰 평균이 높은 순으로 나열하는 문제입니다. 리뷰 한 건이 입력 한 행이지만, 원하는 결과는 식당 한 곳당 한 행입니다.

1. `REST_INFO`와 `REST_REVIEW`를 `REST_ID`로 연결하고 주소가 ‘서울’로 시작하는 식당을 고릅니다.
2. 식당별로 묶어 리뷰 점수의 평균을 구하고 소수점 둘째 자리까지 표시합니다.
3. 반올림 전 평균 내림차순으로 정렬하고, 동점이면 즐겨찾기 수가 많은 식당을 먼저 표시합니다.

[문제 설명](%ED%94%84%EB%A1%9C%EA%B7%B8%EB%9E%98%EB%A8%B8%EC%8A%A4/4/131118.%E2%80%85%EC%84%9C%EC%9A%B8%EC%97%90%E2%80%85%EC%9C%84%EC%B9%98%ED%95%9C%E2%80%85%EC%8B%9D%EB%8B%B9%E2%80%85%EB%AA%A9%EB%A1%9D%E2%80%85%EC%B6%9C%EB%A0%A5%ED%95%98%EA%B8%B0/README.md) · [제출한 SQL](%ED%94%84%EB%A1%9C%EA%B7%B8%EB%9E%98%EB%A8%B8%EC%8A%A4/4/131118.%E2%80%85%EC%84%9C%EC%9A%B8%EC%97%90%E2%80%85%EC%9C%84%EC%B9%98%ED%95%9C%E2%80%85%EC%8B%9D%EB%8B%B9%E2%80%85%EB%AA%A9%EB%A1%9D%E2%80%85%EC%B6%9C%EB%A0%A5%ED%95%98%EA%B8%B0/%EC%84%9C%EC%9A%B8%EC%97%90%E2%80%85%EC%9C%84%EC%B9%98%ED%95%9C%E2%80%85%EC%8B%9D%EB%8B%B9%E2%80%85%EB%AA%A9%EB%A1%9D%E2%80%85%EC%B6%9C%EB%A0%A5%ED%95%98%EA%B8%B0.sql) · [전체 풀이](프로그래머스)

자동 등록에는 [BaekjoonHub](https://github.com/BaekjoonHub/BaekjoonHub)를 사용합니다.

---

[← 2-1 JOIN·집계 기초](https://github.com/wjsworud1025/SQL_study) · [전체 학습 경로](https://github.com/wjsworud1025/wjsworud1025#학습-경로) · [다음 → 2-3 Astara DB Studio](https://github.com/wjsworud1025/myslq_study_tool)
