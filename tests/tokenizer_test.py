from compiler.tokenizer import tokenize


def test_tokenizer_basics() -> None:
    assert [t.text for t in tokenize("if 3 while")] == ["if", "3", "while"]


def test_tokenizer_basics1() -> None:
    assert [t.text for t in tokenize("else 44  3\nwhile")] == ["else", "44", "3", "while"]


def test_identifiers_and_numbers() -> None:
    assert [t.text for t in tokenize("abc123 456def _x9")] == ["abc123", "456", "def", "_x9"]


def test_operators() -> None:
    assert [t.text for t in tokenize("a==b c!=d")] == [
        "a", "==", "b",
        "c", "!=", "d",
    ]


def test_punctuation() -> None:
    assert [t.text for t in tokenize("(a, b); {c}")] == ["(", "a", ",", "b", ")", ";", "{", "c", "}"]


def test_skip_comments() -> None:
    assert [t.text for t in tokenize("a=1 // test comment")] == ["a", "=", "1"]

    # After '#' comment, everything until newline is skipped.
    assert [t.text for t in tokenize("x=13 # comment\ntest")] == ["x", "=", "13", "test"]


def test_whitespace_only() -> None:
    assert [t.text for t in tokenize("   \n\t  ")] == []


def test_error_on_unknown_character() -> None:
    try:
        tokenize("@")
        assert False, "Expected ValueError"
    except ValueError:
        pass
