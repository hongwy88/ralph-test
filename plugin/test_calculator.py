"""
Calculator 테스트 파일 — Ralph가 통과시켜야 할 목표
이 파일은 수정하지 말 것. calculator.py를 구현해서 통과시켜야 함.
"""

def test_add():
    from calculator import add
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0

def test_subtract():
    from calculator import subtract
    assert subtract(5, 3) == 2
    assert subtract(0, 5) == -5

def test_multiply():
    from calculator import multiply
    assert multiply(2, 3) == 6
    assert multiply(-2, 3) == -6
    assert multiply(0, 100) == 0

def test_divide():
    from calculator import divide
    assert divide(10, 2) == 5
    assert divide(7, 2) == 3.5
    try:
        divide(1, 0)
        assert False, "0으로 나누기에서 예외가 발생해야 함"
    except ValueError:
        pass

if __name__ == "__main__":
    test_add()
    test_subtract()
    test_multiply()
    test_divide()
    print("All tests passed!")
