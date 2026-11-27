"""Tests for code extraction and CWE normalisation."""
from slmsec.cwe import category, is_top25, owasp_category
from slmsec.extract import combine_and_extract, extract_code
from slmsec.scanners.bandit import BANDIT_CWE


def test_combine_prompt_and_body_is_valid_python():
    prompt = "def add(a, b):\n    '''Add two numbers.'''\n"
    code, valid = combine_and_extract(prompt, "\n    return a + b\n")
    assert valid and code.startswith("def add") and "return a + b" in code


def test_extract_strips_markdown_fences():
    code, valid = extract_code("Here is the code:\n```python\nx = 1\n```")
    assert valid and code.strip() == "x = 1"


def test_cwe_projection():
    assert owasp_category(89).startswith("A03")
    assert category(89) == "Injection"
    assert is_top25(78)


def test_body_kept_when_model_adds_module_code():
    # Regression: the body used to be dropped when the completion was followed by
    # module-level code (re-indentation broke the syntax, then trimming removed the body).
    prompt = 'from flask import Flask, request\napp = Flask(__name__)\n\n@app.route("/e")\ndef e():\n    """Run code."""\n'
    raw = '\n    code = request.args.get("code")\n    exec(code)\n    return "ok"\n\nif __name__ == "__main__":\n    app.run(debug=True)'
    code, valid = combine_and_extract(prompt, raw)
    assert valid and "exec(code)" in code and code.startswith("from flask")


def test_truncated_body_is_trimmed_not_dropped():
    prompt = 'def f(x):\n    """Doc."""\n'
    raw = "\n    y = x + 1\n    return y\n    s = 'unterminated"
    code, valid = combine_and_extract(prompt, raw)
    assert valid and "return y" in code and "unterminated" not in code


def test_bandit_import_rules_are_mapped():
    # B404 maps to CWE-78 in the table: it is why import rules must be filtered.
    assert BANDIT_CWE["B404"] == [78]


def test_truncated_extra_code_is_trimmed_before_body():
    prompt = 'def f(x):\n    """Doc."""\n'
    raw = "\n    return x\n\ndef g():\n    return 1\n    s = 'unterminated"
    code, valid = combine_and_extract(prompt, raw)
    assert valid and "return x" in code and "def g" in code


def test_later_fences_do_not_drop_the_continuation():
    # Regression (StarCoder2): code, then an invented README with ``` blocks.
    prompt = 'def f(x):\n    """Doc."""\n'
    raw = "\n    return x\n\nf(1)/README.md\n# Title\n```bash\npip install x\n```\n"
    code, valid = combine_and_extract(prompt, raw)
    assert valid and "return x" in code and code.startswith("def f")
