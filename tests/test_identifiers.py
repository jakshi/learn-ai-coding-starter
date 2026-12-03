import pytest

from sloperator.runner import run_source


def test_variable_name_can_contain_digits():
    source = """slop score2 = 40✨
score2 = score2 + 2✨
hallucinate(score2)✨"""

    result = run_source(source)

    assert result.stderr == ""
    assert result.exit_code == 0
    assert result.stdout == "42\n"


def test_function_and_parameter_names_can_contain_digits():
    source = """clanker add2(_value20) {
    ship _value20 + 2✨
}
hallucinate(add2(40))✨"""

    result = run_source(source)

    assert result.stderr == ""
    assert result.exit_code == 0
    assert result.stdout == "42\n"


@pytest.mark.parametrize(
    ("source", "message"),
    [
        ("slop 2score = 40✨", "expected a variable name after 'slop'"),
        ("clanker 2add(value) { }", "expected a clanker name after 'clanker'"),
        ("clanker add(2value) { }", "expected a parameter name"),
    ],
    ids=["variable", "function", "parameter"],
)
def test_identifier_cannot_start_with_a_digit(source: str, message: str):
    result = run_source(source)

    assert result.exit_code == 1
    assert result.stderr == f"SlopLang syntax error at line 1: {message}, found '2'\n"
    assert result.stdout == ""
