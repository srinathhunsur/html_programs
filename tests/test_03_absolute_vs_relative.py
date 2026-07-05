"""Tests for 03_absolute_vs_relative.html — absolute vs relative URL concepts."""


class TestAbsoluteRelativeStructure:
    def test_has_doctype(self, absolute_vs_relative):
        raw, _ = absolute_vs_relative
        assert raw.strip().startswith("<!DOCTYPE html>")

    def test_has_html_tag_with_lang(self, absolute_vs_relative):
        _, soup = absolute_vs_relative
        assert soup.find("html").get("lang") == "en"

    def test_has_charset_meta(self, absolute_vs_relative):
        _, soup = absolute_vs_relative
        meta = soup.find("meta", attrs={"charset": True})
        assert meta is not None

    def test_has_viewport_meta(self, absolute_vs_relative):
        _, soup = absolute_vs_relative
        assert soup.find("meta", attrs={"name": "viewport"}) is not None

    def test_title(self, absolute_vs_relative):
        _, soup = absolute_vs_relative
        assert soup.find("title").string == "EP04 - Absolute vs Relative URLs"


class TestAbsoluteRelativeHeadings:
    def test_h1_text(self, absolute_vs_relative):
        _, soup = absolute_vs_relative
        assert soup.find("h1").string == "Absolute vs Relative URLs"

    def test_has_three_h2_sections(self, absolute_vs_relative):
        _, soup = absolute_vs_relative
        h2s = soup.find_all("h2")
        assert len(h2s) == 3

    def test_h2_texts(self, absolute_vs_relative):
        _, soup = absolute_vs_relative
        h2_texts = [h2.get_text() for h2 in soup.find_all("h2")]
        assert "Absolute URLs" in h2_texts
        assert "Relative URLs" in h2_texts
        assert "Simple Rule" in h2_texts


class TestAbsoluteURLs:
    def test_google_absolute_link(self, absolute_vs_relative):
        _, soup = absolute_vs_relative
        link = soup.find("a", href="https://www.google.com")
        assert link is not None
        assert "Google" in link.get_text()

    def test_wikipedia_absolute_link(self, absolute_vs_relative):
        _, soup = absolute_vs_relative
        link = soup.find("a", href="https://www.wikipedia.org")
        assert link is not None
        assert link["target"] == "_blank"
        assert "Wikipedia" in link.get_text()

    def test_absolute_urls_use_https(self, absolute_vs_relative):
        _, soup = absolute_vs_relative
        absolute_links = [
            a for a in soup.find_all("a")
            if a["href"].startswith("http")
        ]
        for link in absolute_links:
            assert link["href"].startswith("https://"), (
                f"Absolute link {link['href']} should use HTTPS"
            )


class TestRelativeURLs:
    def test_link_to_basic_links(self, absolute_vs_relative):
        _, soup = absolute_vs_relative
        link = soup.find("a", href="01_basic_links.html")
        assert link is not None

    def test_link_to_images(self, absolute_vs_relative):
        _, soup = absolute_vs_relative
        link = soup.find("a", href="02_images.html")
        assert link is not None

    def test_link_to_personal_card(self, absolute_vs_relative):
        _, soup = absolute_vs_relative
        link = soup.find("a", href="04_personal_card.html")
        assert link is not None

    def test_relative_urls_are_filenames_only(self, absolute_vs_relative):
        _, soup = absolute_vs_relative
        relative_links = [
            a for a in soup.find_all("a")
            if not a["href"].startswith("http")
        ]
        for link in relative_links:
            assert "/" not in link["href"], (
                f"Relative link {link['href']} should be filename only"
            )

    def test_total_link_count(self, absolute_vs_relative):
        _, soup = absolute_vs_relative
        assert len(soup.find_all("a")) == 5


class TestSimpleRuleSection:
    def test_has_strong_tags(self, absolute_vs_relative):
        _, soup = absolute_vs_relative
        strongs = soup.find_all("strong")
        assert len(strongs) >= 2

    def test_explains_external_vs_own(self, absolute_vs_relative):
        _, soup = absolute_vs_relative
        strong_texts = [s.get_text() for s in soup.find_all("strong")]
        assert "External website" in strong_texts
        assert "Your own page" in strong_texts
