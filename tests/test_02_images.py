"""Tests for 02_images.html — demonstrates image usage in HTML."""


class TestImagesStructure:
    def test_has_doctype(self, images):
        raw, _ = images
        assert raw.strip().startswith("<!DOCTYPE html>")

    def test_has_html_tag_with_lang(self, images):
        _, soup = images
        assert soup.find("html").get("lang") == "en"

    def test_has_charset_meta(self, images):
        _, soup = images
        meta = soup.find("meta", attrs={"charset": True})
        assert meta is not None

    def test_has_viewport_meta(self, images):
        _, soup = images
        assert soup.find("meta", attrs={"name": "viewport"}) is not None

    def test_title(self, images):
        _, soup = images
        assert soup.find("title").string == "EP04 - Basic Images"


class TestImagesHeadings:
    def test_h1_text(self, images):
        _, soup = images
        assert soup.find("h1").string == "Basic Images"

    def test_has_five_h2_sections(self, images):
        _, soup = images
        assert len(soup.find_all("h2")) == 5

    def test_h2_topics(self, images):
        _, soup = images
        h2_texts = [h2.get_text() for h2 in soup.find_all("h2")]
        assert "1. Image from the Web" in h2_texts
        assert "2. Image with Different Size" in h2_texts
        assert "3. Broken Image — Shows Alt Text" in h2_texts  # noqa: RUF001
        assert "4. Clickable Image — Image as a Link" in h2_texts  # noqa: RUF001
        assert "5. Go Back to Links Page" in h2_texts


class TestImagesContent:
    def test_total_image_count(self, images):
        _, soup = images
        assert len(soup.find_all("img")) == 4

    def test_all_images_have_alt(self, images):
        _, soup = images
        for img in soup.find_all("img"):
            assert img.get("alt"), f"Image {img.get('src')} missing alt text"

    def test_all_images_have_width(self, images):
        _, soup = images
        for img in soup.find_all("img"):
            assert img.get("width"), f"Image {img.get('src')} missing width"

    def test_web_image_src(self, images):
        _, soup = images
        imgs = soup.find_all("img")
        assert imgs[0]["src"].startswith("https://")

    def test_different_size_image(self, images):
        _, soup = images
        imgs = soup.find_all("img")
        assert imgs[0]["width"] != imgs[1]["width"]

    def test_broken_image_alt(self, images):
        _, soup = images
        img = soup.find("img", src="wrong-file-name.jpg")
        assert img is not None
        assert img["alt"] == "This image could not load"


class TestImagesClickableImage:
    def test_image_wrapped_in_link(self, images):
        _, soup = images
        link = soup.find("a", href="https://www.firefox.com/en-US/")
        assert link is not None
        assert link.find("img") is not None

    def test_clickable_image_opens_new_tab(self, images):
        _, soup = images
        link = soup.find("a", href="https://www.firefox.com/en-US/")
        assert link["target"] == "_blank"


class TestImagesNavigation:
    def test_back_link_to_links_page(self, images):
        _, soup = images
        link = soup.find("a", href="01_basic_links.html")
        assert link is not None
        assert "Links" in link.string
