# Plugin 방식 Ralph 테스트

## 사전 준비

```bash
# 1. ralph-wiggum 플러그인 설치 (최초 1회)
claude plugin install https://github.com/anthropics/claude-code/tree/main/plugins/ralph-wiggum

# 2. 이 폴더에서 git 초기화 (Stop Hook 동작에 필요)
git init
```

## 실행

```bash
# Claude Code 실행
claude

# 아래 커맨드 입력
/ralph-loop \
  "test_calculator.py의 모든 테스트를 통과하는 calculator.py를 구현하라. \
  add, subtract, multiply, divide 함수를 구현하고, \
  divide는 0으로 나누면 ValueError를 발생시켜야 한다. \
  test_calculator.py는 절대 수정하지 말 것. \
  python3 test_calculator.py 실행 후 'All tests passed!' 출력되면 \
  <promise>ALL TESTS PASSING</promise>을 출력하라." \
  --completion-promise "ALL TESTS PASSING" \
  --max-iterations 10
```

## 모니터링 (다른 터미널에서)

```bash
# 현재 iteration 확인
grep '^iteration:' .claude/ralph-loop.local.md

# 전체 상태 확인
cat .claude/ralph-loop.local.md
```

## 강제 종료 (필요 시)

```bash
rm .claude/ralph-loop.local.md
```

## Shell 방식과 비교 포인트

| 항목 | Shell 방식 | Plugin 방식 |
|------|-----------|------------|
| 컨텍스트 | 매 반복 새로 시작 | 단일 세션 유지 |
| 상태 관리 | activity.md에 직접 기록 | 컨텍스트가 기억 |
| 속도 | 느림 (매번 새 세션) | 빠름 |
| 장기 안정성 | 높음 | 반복 많아지면 흔들릴 수 있음 |
