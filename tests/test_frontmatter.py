"""Frontmatter 解析器测试"""

import pytest
from mini_claude.frontmatter import parse_frontmatter, format_frontmatter, FrontmatterResult


class TestParseFrontmatter:
    def test_basic_frontmatter(self):
        content = "---\nname: test\ntype: user\n---\nHello world"
        result = parse_frontmatter(content)
        assert result.meta == {"name": "test", "type": "user"}
        assert result.body == "Hello world"

    def test_no_frontmatter(self):
        content = "Just plain text"
        result = parse_frontmatter(content)
        assert result.meta == {}
        assert result.body == "Just plain text"

    def test_empty_frontmatter(self):
        content = "---\n---\nHello"
        result = parse_frontmatter(content)
        assert result.meta == {}
        assert result.body == "Hello"

    def test_unclosed_frontmatter(self):
        content = "---\nname: test\nHello"
        result = parse_frontmatter(content)
        assert result.meta == {}
        assert result.body == content

    def test_value_with_colon(self):
        content = "---\ntitle: Hello: World\n---\nBody"
        result = parse_frontmatter(content)
        assert result.meta["title"] == "Hello: World"

    def test_empty_key_skipped(self):
        content = "---\n: value\nname: test\n---\nBody"
        result = parse_frontmatter(content)
        assert "name" in result.meta
        assert "" not in result.meta

    def test_line_without_colon_skipped(self):
        content = "---\nno colon here\nname: test\n---\nBody"
        result = parse_frontmatter(content)
        assert result.meta == {"name": "test"}

    def test_whitespace_trimming(self):
        content = "---\n  name  :  test  \n---\n  Body  "
        result = parse_frontmatter(content)
        assert result.meta == {"name": "test"}
        assert result.body == "Body"

    def test_empty_content(self):
        result = parse_frontmatter("")
        assert result.meta == {}
        assert result.body == ""


class TestFormatFrontmatter:
    def test_basic_format(self):
        result = format_frontmatter({"name": "test"}, "Hello")
        assert result == "---\nname: test\n---\n\nHello"

    def test_empty_meta(self):
        result = format_frontmatter({}, "Hello")
        assert result == "---\n---\n\nHello"

    def test_multiple_keys(self):
        result = format_frontmatter({"name": "test", "type": "user"}, "Body")
        assert "---" in result
        assert "name: test" in result
        assert "type: user" in result
        assert "Body" in result


class TestRoundTrip:
    def test_parse_format_roundtrip(self):
        original_meta = {"name": "test", "type": "user", "description": "A test"}
        original_body = "Hello world"
        formatted = format_frontmatter(original_meta, original_body)
        parsed = parse_frontmatter(formatted)
        assert parsed.meta == original_meta
        assert parsed.body == original_body
