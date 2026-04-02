#!/bin/bash
# ralph.sh — Shell 방식 Ralph 루프
# 사용법: ./ralph.sh [최대반복횟수]
# 예시:   ./ralph.sh 10

MAX_ITERATIONS=${1:-10}

echo "🔄 Ralph 시작 (최대 ${MAX_ITERATIONS}회)"
echo "================================"

for i in $(seq 1 $MAX_ITERATIONS); do
    echo ""
    echo "=== Iteration $i / $MAX_ITERATIONS ==="

    # 매 반복마다 새 컨텍스트로 Claude Code 실행
    output=$(claude --dangerously-skip-permissions -p "$(cat PROMPT.md)")

    echo "$output"

    # COMPLETE 신호 감지 시 종료
    if echo "$output" | grep -q "<promise>COMPLETE</promise>"; then
        echo ""
        echo "✅ 모든 태스크 완료! Ralph 종료합니다."
        exit 0
    fi
done

echo ""
echo "⚠️  최대 반복 횟수(${MAX_ITERATIONS}회) 도달. PRD.md에서 미완료 태스크를 확인하세요."
