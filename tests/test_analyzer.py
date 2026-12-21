
from analyzer import analyze_code


def test_clean_python_code():
    code = "def add(a, b):\n    return a + b"
    result = analyze_code(code)

    assert result["valid"] is True
    assert result["issues"] == []


def test_syntax_error_detection():
    code = "def add(:\n    return 10"
    result = analyze_code(code)

    assert result["valid"] is False
    assert result["issues"][0]["severity"] == "Error"


def test_bare_except_detection():
    code = "try:\n    print('Hello')\nexcept:\n    pass"
    result = analyze_code(code)

    assert any(
        "bare except" in issue["message"]
        for issue in result["issues"]
    )


def test_eval_detection():
    code = 'result = eval("2 + 3")'
    result = analyze_code(code)

    assert any(
        "eval()" in issue["message"]
        for issue in result["issues"]
    )
