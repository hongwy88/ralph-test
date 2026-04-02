# Ralph 실행 지침

## 매 반복마다 해야 할 일

1. activity.md를 읽고 이전 작업 내역과 현재 상태를 파악한다
2. PRD.md를 읽고 아직 passes: false인 태스크를 확인한다
3. 미완료 태스크 중 **딱 하나만** 골라서 구현한다
4. 구현 후 `python3 test_markdown.py`를 실행해서 해당 기능이 통과하는지 검증한다
5. activity.md에 이번 작업 내역을 로그로 추가한다 (반복 번호, 구현 내용, 테스트 결과)
6. PRD.md에서 완료된 태스크의 passes를 true로 업데이트한다

## 완료 판단

모든 태스크가 passes: true이고, 테스트가 전부 통과하면:
반드시 아래 태그를 출력하고 종료한다.

<promise>COMPLETE</promise>

## 주의사항

- test_markdown.py는 절대 수정하지 않는다
- placeholder나 최소 구현 금지 — 완전한 구현만
- 한 번에 하나의 태스크만 구현한다 (여러 개 한꺼번에 금지)
- 거짓으로 <promise>COMPLETE</promise>를 출력하지 않는다
- 새로운 기능 추가 시 기존에 통과하던 테스트가 깨지지 않도록 주의한다
