import pytest
from brackets import check_brackets

@pytest.mark.parametrize(
    "brackets, expected",
    [
        ("(((([{}]))))", "Сбалансированно"),
        ("[([])((([[[]]])))]{()}", "Сбалансированно"),
        ("{{[()]}}", "Сбалансированно"),
        ("}{", "Несбалансированно"),
        ("{{[(])]}}", "Несбалансированно"),
        ("[[{())}]", "Несбалансированно"),
    ]
)
def test_check_brackets(brackets, expected):
    assert check_brackets(brackets) == expected