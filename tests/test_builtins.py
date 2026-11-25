from io import StringIO

import pytest

from sloperator.evaluator import Interpreter
from sloperator.evaluator.values import Builtin, Value
from sloperator.lexer import tokenize
from sloperator.parser import parse


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("capture()✨", ()),
        ("capture(1)✨", (1,)),
        ("capture(1, “two”, ✅)✨", (1, "two", True)),
    ],
)
def test_builtin_receives_tuple_arguments(source: str, expected: tuple[Value, ...]):
    calls: list[tuple[Value, ...]] = []

    def capture(arguments: tuple[Value, ...], line: int) -> Value:
        assert isinstance(arguments, tuple)
        assert line == 1
        calls.append(arguments)
        return None

    interpreter = Interpreter(StringIO())
    interpreter.globals.declare("capture", Builtin("capture", capture), False, 0)
    interpreter.run(parse(tokenize(source)))

    assert calls == [expected]
