import pytest
from jinja2 import Environment

def test_default_filter_with_none_and_undefined():
    """Verify Jinja default filter boolean truthiness and none handling."""
    env = Environment()
    template = env.from_string("Hello {{ name | default('Guest', true) }}")
    
    # Test with empty string and boolean_flag=True
    assert template.render(name="") == "Hello Guest"
    # Test with None
    assert template.render(name=None) == "Hello Guest"
    # Test with valid string
    assert template.render(name="Alice") == "Hello Alice"

def test_default_filter_without_boolean_flag():
    env = Environment()
    template = env.from_string("Value: {{ val | default('fallback') }}")
    assert template.render(val="") == "Value: "
    assert template.render(val="custom") == "Value: custom"
