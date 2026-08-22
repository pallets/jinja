from jinja2 import Environment


def test_indent_filter_first_true_blank_false_on_empty_content():
    env = Environment()
    template = env.from_string("{% filter indent(4, first=True) %}{% endfilter %}")
    result = template.render()
    assert result == "", (
        "Expected no indentation for empty content with first=True, blank=False"
    )


def test_indent_filter_first_true_blank_false_on_non_empty_content():
    env = Environment()
    template = env.from_string("{% filter indent(4, first=True) %}Hello{% endfilter %}")
    result = template.render()
    assert result == "    Hello", (
        "Expected indentation for non-empty content with first=True, blank=False"
    )
