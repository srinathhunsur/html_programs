import os

import pytest
from bs4 import BeautifulSoup

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _load_html(filename):
    filepath = os.path.join(ROOT_DIR, filename)
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    return content, BeautifulSoup(content, "html.parser")


@pytest.fixture
def sample1():
    return _load_html("sample1.html")


@pytest.fixture
def sample2():
    return _load_html("sample2.html")


@pytest.fixture
def basic_links():
    return _load_html("01_basic_links.html")


@pytest.fixture
def images():
    return _load_html("02_images.html")


@pytest.fixture
def absolute_vs_relative():
    return _load_html("03_absolute_vs_relative.html")


@pytest.fixture
def personal_card():
    return _load_html("04_personal_card.html")
