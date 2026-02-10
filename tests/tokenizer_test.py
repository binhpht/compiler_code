from compiler.tokenizer import tokenize


def test_tokenizer_basics() -> None:
    assert tokenize("if  3\nwhile") == ["if", "3", "while"]


def test_tokenizer_basics1() -> None:
    assert tokenize("else 44  3\nwhile") == ["else", "44", "3", "while"]


def test_identifiers_and_numbers() -> None:
    assert tokenize("abc123 456def _x9") == ["abc123", "456", "def", "_x9"]


def test_operators() -> None:
    assert tokenize("a==b c!=d") == [
        "a", "==", "b",
        "c", "!=", "d"
    ]


def test_punctuation() -> None:
    assert tokenize("(a, b); {c}") == ["(", "a", ",", "b", ")", ";", "{", "c", "}"]


def test_skip_comments() -> None:
    assert tokenize("a=1 // test comment") == ["a", "=", "1"]
    assert tokenize("x=13 # comment\test") == ["x", "=", "13"]


def test_whitespace_only() -> None:
    assert tokenize("   \n\t  ") == []


def test_error_on_unknown_character() -> None:
    try:
        tokenize("@")
        assert False, "Expected ValueError"
    except ValueError:
        pass
