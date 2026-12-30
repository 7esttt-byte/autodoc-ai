"""Tests for Doc Generator"""

from autodoc.generator import DocGenerator


def test_generator():
    gen = DocGenerator()
    readme = gen.generate_readme("print('hello')")
    assert "# Auto-generated README" in readme
