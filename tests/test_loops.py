from sloperator.runner import run_source


def test_initially_false_condition_skips_loop_body():
    source = """ralph ❌ {
    hallucinate(“never”)✨
}"""
    result = run_source(source)

    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == ""
