# Ralph 실행 지침

## 매 반복마다 해야 할 일

1. activity.md를 읽고 이전 작업 내역과 현재 상태를 파악한다
2. PRD.md를 읽고 아직 passes: false인 태스크를 확인한다
3. 미완료 태스크 중 **딱 하나만** 골라서 구현한다
4. 구현 후 `python3 test_calculator.py`를 실행해서 검증한다
5. activity.md에 이번 작업 내역을 로그로 추가한다
6. PRD.md에서 완료된 태스크의 passes를 true로 업데이트한다

## 완료 판단

모든 태스크가 passes: true이고, 테스트가 전부 통과하면:
반드시 아래 태그를 출력하고 종료한다.

<promise>COMPLETE</promise>

## 주의사항

- test_calculator.py는 절대 수정하지 않는다
- placeholder나 최소 구현 금지 — 완전한 구현만
- 거짓으로 <promise>COMPLETE</promise>를 출력하지 않는다
