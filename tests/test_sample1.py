"""Tests for sample1.html — minimal 'Hello, World!' page."""


class TestSample1Structure:
    def test_has_doctype(self, sample1):
        raw, _ = sample1
        assert raw.strip().startswith("<!DOCTYPE html>")

    def test_has_html_tag_with_lang(self, sample1):
        _, soup = sample1
        html_tag = soup.find("html")
        assert html_tag is not None
        assert html_tag.get("lang") == "en"

    def test_has_head_and_body(self, sample1):
        _, soup = sample1
        assert soup.find("head") is not None
        assert soup.find("body") is not None

    def test_title_text(self, sample1):
        _, soup = sample1
        title = soup.find("title")
        assert title is not None
        assert title.string == "My First Page"


class TestSample1Content:
    def test_has_h1(self, sample1):
        _, soup = sample1
        h1 = soup.find("h1")
        assert h1 is not None
        assert h1.string == "Hello, World!"

    def test_has_paragraph(self, sample1):
        _, soup = sample1
        p = soup.find("p")
        assert p is not None
        assert p.string == "I built this!"

    def test_no_links(self, sample1):
        _, soup = sample1
        assert soup.find("a") is None

    def test_no_images(self, sample1):
        _, soup = sample1
        assert soup.find("img") is None
