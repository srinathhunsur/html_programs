"""Tests for 04_personal_card.html — a personal profile card page."""


class TestPersonalCardStructure:
    def test_has_doctype(self, personal_card):
        raw, _ = personal_card
        assert raw.strip().startswith("<!DOCTYPE html>")

    def test_has_html_tag_with_lang(self, personal_card):
        _, soup = personal_card
        assert soup.find("html").get("lang") == "en"

    def test_has_charset_meta(self, personal_card):
        _, soup = personal_card
        meta = soup.find("meta", attrs={"charset": True})
        assert meta is not None

    def test_has_viewport_meta(self, personal_card):
        _, soup = personal_card
        assert soup.find("meta", attrs={"name": "viewport"}) is not None

    def test_title(self, personal_card):
        _, soup = personal_card
        assert soup.find("title").string == "My Personal Card"


class TestPersonalCardProfile:
    def test_profile_image_exists(self, personal_card):
        _, soup = personal_card
        imgs = soup.find_all("img")
        assert len(imgs) >= 1

    def test_profile_image_has_alt(self, personal_card):
        _, soup = personal_card
        img = soup.find("img")
        assert img.get("alt"), "Profile image missing alt text"

    def test_profile_image_has_width(self, personal_card):
        _, soup = personal_card
        img = soup.find("img")
        assert img.get("width") == "120"

    def test_name_in_h1(self, personal_card):
        _, soup = personal_card
        h1 = soup.find("h1")
        assert h1 is not None
        assert h1.string == "Alex Kumar"

    def test_subtitle_paragraph(self, personal_card):
        _, soup = personal_card
        p = soup.find("p")
        assert p is not None
        assert "Web Developer" in p.get_text()


class TestPersonalCardAboutMe:
    def test_about_me_heading(self, personal_card):
        _, soup = personal_card
        h2s = soup.find_all("h2")
        h2_texts = [h2.get_text() for h2 in h2s]
        assert "About Me" in h2_texts

    def test_about_me_content(self, personal_card):
        _, soup = personal_card
        body_text = soup.find("body").get_text()
        assert "Sri Learning Hub" in body_text

    def test_has_strong_tag(self, personal_card):
        _, soup = personal_card
        strong = soup.find("strong")
        assert strong is not None
        assert "EP04" in strong.get_text()


class TestPersonalCardConnections:
    def test_connect_heading(self, personal_card):
        _, soup = personal_card
        h2s = soup.find_all("h2")
        h2_texts = [h2.get_text() for h2 in h2s]
        assert "Connect With Me" in h2_texts

    def test_has_unordered_list(self, personal_card):
        _, soup = personal_card
        ul = soup.find("ul")
        assert ul is not None

    def test_four_list_items(self, personal_card):
        _, soup = personal_card
        items = soup.find("ul").find_all("li")
        assert len(items) == 4

    def test_email_link(self, personal_card):
        _, soup = personal_card
        link = soup.find("a", href=lambda h: h and h.startswith("mailto:"))
        assert link is not None
        assert link["href"] == "mailto:alex@example.com"

    def test_github_link(self, personal_card):
        _, soup = personal_card
        link = soup.find("a", href="https://github.com")
        assert link is not None
        assert link["target"] == "_blank"

    def test_linkedin_link(self, personal_card):
        _, soup = personal_card
        link = soup.find("a", href="https://linkedin.com")
        assert link is not None
        assert link["target"] == "_blank"

    def test_youtube_link(self, personal_card):
        _, soup = personal_card
        link = soup.find("a", href="https://www.youtube.com")
        assert link is not None
        assert link["target"] == "_blank"

    def test_all_social_links_open_new_tab(self, personal_card):
        _, soup = personal_card
        social_links = [
            a for a in soup.find("ul").find_all("a")
            if a["href"].startswith("http")
        ]
        for link in social_links:
            assert link.get("target") == "_blank", (
                f"Social link {link['href']} should open in new tab"
            )


class TestPersonalCardNavigation:
    def test_has_horizontal_rules(self, personal_card):
        _, soup = personal_card
        hrs = soup.find_all("hr")
        assert len(hrs) == 3

    def test_back_link(self, personal_card):
        _, soup = personal_card
        link = soup.find("a", href="01_basic_links.html")
        assert link is not None
        assert "Links" in link.get_text()
