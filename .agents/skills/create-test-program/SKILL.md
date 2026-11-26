---
name: create-test-program
description: Create a runnable SlopLang example and an exact-output regression test. Use when asked to demonstrate a language feature with an example or test program.
---

# Create a test program

Use project-root paths and run commands from the project root.

1. Identify the requested language feature. Ask for it if missing.
2. Read `docs/spec.md` for the feature's syntax and behavior. If the feature is undocumented or ambiguous, clarify before writing code.
3. Inspect existing `examples/` programs and test conventions, including `tests/test_examples.py` and `tests/test_example_outputs.py` if it exists. Preserve existing examples and tests.
4. Write a small, deterministic `examples/<feature>.slop` program demonstrating the feature. It must terminate successfully and produce nonempty output, as required by the example suite. Derive the expected output from the spec rather than copying the interpreter's observed output.
5. Add a focused test in `tests/test_example_outputs.py`, creating the file if needed:
   - Read the actual example file as UTF-8; resolve its path relative to `__file__`, not the working directory.
   - Pass its contents to `sloperator.runner.run_source` instead of duplicating the program in the test.
   - Assert `exit_code == 0`, `stderr == ""`, and exact `stdout`, including spaces, Unicode, and trailing newlines. Avoid stripping or normalizing output.
6. Run `uv run ruff format`, then `uv run pytest tests/test_example_outputs.py tests/test_examples.py -q`. Follow the project's `validate` skill for the full validation checks.
7. Report the example path, test name, expected output, and check results. If execution disagrees with the spec, report the failure; keep the spec-derived expectation and leave interpreter changes for a separate request.
