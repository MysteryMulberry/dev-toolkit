import pytest
from dev_toolkit.template import TemplateEngine


class TestTemplateEngine:
    def test_simple_variable(self):
        engine = TemplateEngine()
        assert engine.render("Hello {{ name }}!", {"name": "World"}) == "Hello World!"

    def test_nested_variable(self):
        engine = TemplateEngine()
        result = engine.render("{{ user.name }}", {"user": {"name": "Alice"}})
        assert result == "Alice"

    def test_filter_upper(self):
        engine = TemplateEngine()
        result = engine.render("{{ name|upper }}", {"name": "alice"})
        assert result == "ALICE"

    def test_filter_lower(self):
        engine = TemplateEngine()
        result = engine.render("{{ name|lower }}", {"name": "ALICE"})
        assert result == "alice"

    def test_custom_filter(self):
        engine = TemplateEngine()
        engine.register_filter("reverse", lambda x: x[::-1])
        result = engine.render("{{ name|reverse }}", {"name": "hello"})
        assert result == "olleh"

    def test_missing_variable(self):
        engine = TemplateEngine()
        result = engine.render("{{ missing }}", {})
        assert result == ""
