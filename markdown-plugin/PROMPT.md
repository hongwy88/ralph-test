# 마크다운 변환기 구현 지침

test_markdown.py의 모든 테스트를 통과하는 markdown_converter.py를 구현하라.

## 구현할 기능 (한 번에 하나씩)

1. h1, h2, h3 헤더 (`# 제목` → `<h1>제목</h1>`)
2. bold (`**텍스트**` → `<strong>텍스트</strong>`)
3. italic (`*텍스트*` → `<em>텍스트</em>`)
4. 비순서 리스트 (`- 항목` → `<ul><li>...</li></ul>`)
5. 순서 리스트 (`1. 항목` → `<ol><li>...</li></ol>`)
6. 링크 (`[텍스트](url)` → `<a href="url">텍스트</a>`)
7. 인라인 코드 (`` `코드` `` → `<code>코드</code>`)
8. 코드 블록 (` ``` ` → `<pre><code>...</code></pre>`)
9. 일반 텍스트 단락 (텍스트 → `<p>텍스트</p>`)

## 규칙

- test_markdown.py는 절대 수정하지 말 것
- 한 번에 하나의 기능만 구현할 것
- 구현 후 반드시 `python3 test_markdown.py`로 검증할 것
- 모든 테스트 통과 시 <promise>ALL TESTS PASSING</promise> 출력
