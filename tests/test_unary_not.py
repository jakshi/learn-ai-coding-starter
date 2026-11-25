import pytest

from sloperator.runner import run_source


def test_not_flips_booleans_and_can_be_chained():
    result = run_source("hallucinate(!✅, !❌, !!✅)✨")

    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == "❌ ✅ ✅\n"


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("!!❌", "❌"),
        ("!!!✅", "❌"),
        ("!❌ && ❌", "❌"),
        ("!✅ || ✅", "✅"),
        ("!✅ == ❌", "✅"),
        ("!✅ != ❌", "❌"),
        ("!(1 < 2)", "❌"),
        ("!(❌ || ✅)", "❌"),
    ],
)
def test_not_precedence_and_grouping(expression: str, expected: str):
    result = run_source(f"hallucinate({expression})✨")

    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == f"{expected}\n"


def test_not_evaluates_a_function_call_once():
    source = """clanker ready() {
    hallucinate(“called”)✨
    ship ✅✨
}
slop flag = ❌✨
hallucinate(!flag, !ready())✨"""
    result = run_source(source)

    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == "called\n✅ ❌\n"


@pytest.mark.parametrize(
    ("expression", "type_name"),
    [
        ("0", "number"),
        ("1", "number"),
        ("-1", "number"),
        ("“”", "string"),
        ("“hello”", "string"),
        ("nothing()", "nil"),
        ("nothing", "clanker"),
        ("hallucinate", "clanker"),
    ],
)
def test_not_rejects_non_booleans(expression: str, type_name: str):
    source = (
        "clanker nothing() { }\n"
        "hallucinate(“before”)✨\n"
        f"hallucinate(!\n{expression})✨\n"
        "hallucinate(“after”)✨"
    )
    result = run_source(source)

    assert result.exit_code == 1
    assert result.stdout == "before\n"
    assert result.stderr == (
        "SlopLang runtime error at line 3: "
        f"operand of unary '!' must be a boolean, got {type_name}\n"
    )
