"""Tests for 01_basic_links.html — demonstrates different link types."""


class TestBasicLinksStructure:
    def test_has_doctype(self, basic_links):
        raw, _ = basic_links
        assert raw.strip().startswith("<!DOCTYPE html>")

    def test_has_html_tag_with_lang(self, basic_links):
        _, soup = basic_links
        assert soup.find("html").get("lang") == "en"

    def test_has_head_and_body(self, basic_links):
        _, soup = basic_links
        assert soup.find("head") is not None
        assert soup.find("body") is not None

    def test_has_charset_meta(self, basic_links):
        _, soup = basic_links
        meta = soup.find("meta", attrs={"charset": True})
        assert meta is not None
        assert meta["charset"].upper() == "UTF-8"

    def test_has_viewport_meta(self, basic_links):
        _, soup = basic_links
        assert soup.find("meta", attrs={"name": "viewport"}) is not None

    def test_title(self, basic_links):
        _, soup = basic_links
        assert soup.find("title").string == "EP04 - Basic Links"


class TestBasicLinksHeadings:
    def test_h1_text(self, basic_links):
        _, soup = basic_links
        assert soup.find("h1").string == "Basic Links"

    def test_has_five_h2_sections(self, basic_links):
        _, soup = basic_links
        h2s = soup.find_all("h2")
        assert len(h2s) == 5

    def test_h2_section_names(self, basic_links):
        _, soup = basic_links
        h2_texts = [h2.get_text() for h2 in soup.find_all("h2")]
        assert "1. Basic Link" in h2_texts
        assert "2. Open Link in New Tab" in h2_texts
        assert "3. Email Link" in h2_texts
        assert "4. Phone Link" in h2_texts
        assert "5. Link to Another Page" in h2_texts


class TestBasicLinksLinks:
    def test_total_link_count(self, basic_links):
        _, soup = basic_links
        assert len(soup.find_all("a")) == 5

    def test_google_link(self, basic_links):
        _, soup = basic_links
        link = soup.find("a", href="https://www.google.com")
        assert link is not None
        assert link.string == "Visit Google"
        assert link.get("target") is None

    def test_youtube_link_opens_new_tab(self, basic_links):
        _, soup = basic_links
        link = soup.find("a", href="https://www.youtube.com")
        assert link is not None
        assert link["target"] == "_blank"
        assert "YouTube" in link.string

    def test_email_link(self, basic_links):
        _, soup = basic_links
        link = soup.find("a", href=lambda h: h and h.startswith("mailto:"))
        assert link is not None
        assert link["href"] == "mailto:hello@srilearninghub.com"

    def test_phone_link(self, basic_links):
        _, soup = basic_links
        link = soup.find("a", href=lambda h: h and h.startswith("tel:"))
        assert link is not None
        assert link["href"] == "tel:+919876543210"

    def test_internal_page_link(self, basic_links):
        _, soup = basic_links
        link = soup.find("a", href="02_images.html")
        assert link is not None
        assert "Images" in link.string
