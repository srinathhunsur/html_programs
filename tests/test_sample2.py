"""Tests for sample2.html — page using 10 different HTML tags."""


class TestSample2Structure:
    def test_has_doctype(self, sample2):
        raw, _ = sample2
        assert raw.strip().startswith("<!DOCTYPE html>")

    def test_has_html_tag_with_lang(self, sample2):
        _, soup = sample2
        html_tag = soup.find("html")
        assert html_tag is not None
        assert html_tag.get("lang") == "en"

    def test_has_head(self, sample2):
        _, soup = sample2
        assert soup.find("head") is not None

    def test_has_charset_meta(self, sample2):
        _, soup = sample2
        meta = soup.find("meta", attrs={"charset": True})
        assert meta is not None
        assert meta["charset"].upper() == "UTF-8"

    def test_has_viewport_meta(self, sample2):
        _, soup = sample2
        meta = soup.find("meta", attrs={"name": "viewport"})
        assert meta is not None

    def test_title_text(self, sample2):
        _, soup = sample2
        title = soup.find("title")
        assert title is not None
        assert title.string == "My Page"


class TestSample2Content:
    def test_has_h1(self, sample2):
        _, soup = sample2
        h1 = soup.find("h1")
        assert h1 is not None
        assert "Welcome to My Page" in h1.get_text()

    def test_has_h2(self, sample2):
        _, soup = sample2
        h2 = soup.find("h2")
        assert h2 is not None
        assert h2.string == "My Favourites"

    def test_has_unordered_list(self, sample2):
        _, soup = sample2
        ul = soup.find("ul")
        assert ul is not None
        items = ul.find_all("li")
        assert len(items) == 2

    def test_list_items_content(self, sample2):
        _, soup = sample2
        items = soup.find("ul").find_all("li")
        texts = [li.get_text() for li in items]
        assert "HTML" in texts
        assert "CSS" in texts

    def test_has_link_in_list(self, sample2):
        _, soup = sample2
        link = soup.find("ul").find("a")
        assert link is not None
        assert link.get("href") == "#"

    def test_has_hr(self, sample2):
        _, soup = sample2
        assert soup.find("hr") is not None

    def test_has_div(self, sample2):
        _, soup = sample2
        assert soup.find("div") is not None

    def test_has_button(self, sample2):
        _, soup = sample2
        button = soup.find("button")
        assert button is not None
        assert button.string == "Say Hello!"

    def test_has_emphasis(self, sample2):
        _, soup = sample2
        em = soup.find("em")
        assert em is not None
        assert em.string == "love"

    def test_has_span_with_color(self, sample2):
        _, soup = sample2
        span = soup.find("span")
        assert span is not None
        assert "color" in span.get("style", "")
        assert "orange" in span.get("style", "")

    def test_has_br_tag(self, sample2):
        _, soup = sample2
        assert soup.find("br") is not None


class TestSample2Image:
    def test_image_exists(self, sample2):
        _, soup = sample2
        img = soup.find("img")
        assert img is not None

    def test_image_src(self, sample2):
        _, soup = sample2
        img = soup.find("img")
        assert img["src"] == "cat.jpg"

    def test_image_alt(self, sample2):
        _, soup = sample2
        img = soup.find("img")
        assert img.get("alt") == "Cat"

    def test_image_dimensions(self, sample2):
        _, soup = sample2
        img = soup.find("img")
        assert img.get("width") == "100"
        assert img.get("height") == "100"

    def test_strong_tag(self, sample2):
        _, soup = sample2
        strong = soup.find("strong")
        assert strong is not None
        assert "all 10" in strong.get_text()
