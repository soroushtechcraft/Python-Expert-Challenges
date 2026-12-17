import pytest

from solutions.PY_015.solution import Parser, parse_and_evaluate


@pytest.mark.parametrize(("source", "expected"), [
    ("2+3*4", 14), ("(2+3)*4", 20), ("-3*4+2", -10),
    ("8-3-2", 3), ("--2", 2),
])
def test_precedence_and_associativity(source, expected):
    assert parse_and_evaluate(source) == expected


@pytest.mark.parametrize("source", ["", "2+", "(2*3", "2 3", "2/@3"])
def test_invalid_syntax(source):
    with pytest.raises(SyntaxError):
        Parser(source).parse()


def test_source_position_is_reported():
    with pytest.raises(SyntaxError, match="4"):
        Parser("1 + @").parse()
