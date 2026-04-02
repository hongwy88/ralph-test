"""
마크다운 → HTML 변환기 테스트
이 파일은 수정하지 말 것. markdown_converter.py를 구현해서 통과시켜야 함.
"""
from markdown_converter import convert


def test_h1():
    assert convert("# 제목1") == "<h1>제목1</h1>"

def test_h2():
    assert convert("## 제목2") == "<h2>제목2</h2>"

def test_h3():
    assert convert("### 제목3") == "<h3>제목3</h3>"

def test_bold():
    assert convert("**굵게**") == "<p><strong>굵게</strong></p>"

def test_italic():
    assert convert("*기울임*") == "<p><em>기울임</em></p>"

def test_unordered_list():
    md = "- 항목1\n- 항목2\n- 항목3"
    expected = "<ul>\n<li>항목1</li>\n<li>항목2</li>\n<li>항목3</li>\n</ul>"
    assert convert(md) == expected

def test_ordered_list():
    md = "1. 첫번째\n2. 두번째\n3. 세번째"
    expected = "<ol>\n<li>첫번째</li>\n<li>두번째</li>\n<li>세번째</li>\n</ol>"
    assert convert(md) == expected

def test_link():
    assert convert("[클로드](https://claude.ai)") == '<p><a href="https://claude.ai">클로드</a></p>'

def test_inline_code():
    assert convert("`코드`") == "<p><code>코드</code></p>"

def test_code_block():
    md = "```\nprint('hello')\n```"
    expected = "<pre><code>print('hello')</code></pre>"
    assert convert(md) == expected

def test_paragraph():
    assert convert("일반 텍스트입니다.") == "<p>일반 텍스트입니다.</p>"

def test_combined():
    md = "# 제목\n\n일반 텍스트\n\n- 항목1\n- 항목2"
    expected = "<h1>제목</h1>\n<p>일반 텍스트</p>\n<ul>\n<li>항목1</li>\n<li>항목2</li>\n</ul>"
    assert convert(md) == expected


if __name__ == "__main__":
    test_h1()
    test_h2()
    test_h3()
    test_bold()
    test_italic()
    test_unordered_list()
    test_ordered_list()
    test_link()
    test_inline_code()
    test_code_block()
    test_paragraph()
    test_combined()
    print("All tests passed!")
