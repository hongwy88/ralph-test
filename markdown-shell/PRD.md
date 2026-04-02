# PRD: 마크다운 → HTML 변환기

## 목표

`markdown_converter.py`에 `convert(md: str) -> str` 함수를 구현한다.
test_markdown.py의 모든 테스트를 통과해야 한다.

## 태스크

- passes: false | h1, h2, h3 헤더 변환 구현 (`# 제목` → `<h1>제목</h1>`)
- passes: false | bold 변환 구현 (`**텍스트**` → `<strong>텍스트</strong>`)
- passes: false | italic 변환 구현 (`*텍스트*` → `<em>텍스트</em>`)
- passes: false | 비순서 리스트 변환 구현 (`- 항목` → `<ul><li>...</li></ul>`)
- passes: false | 순서 리스트 변환 구현 (`1. 항목` → `<ol><li>...</li></ol>`)
- passes: false | 링크 변환 구현 (`[텍스트](url)` → `<a href="url">텍스트</a>`)
- passes: false | 인라인 코드 변환 구현 (`` `코드` `` → `<code>코드</code>`)
- passes: false | 코드 블록 변환 구현 (` ``` ` → `<pre><code>...</code></pre>`)
- passes: false | 일반 텍스트 단락 변환 구현 (텍스트 → `<p>텍스트</p>`)
- passes: false | 복합 입력 테스트 통과 (헤더 + 단락 + 리스트 혼합)
- passes: false | python3 test_markdown.py 실행 시 "All tests passed!" 출력 확인

## 완료 조건

모든 태스크의 passes가 true이고,
`python3 test_markdown.py` 실행 결과가 "All tests passed!" 이면 완료.
