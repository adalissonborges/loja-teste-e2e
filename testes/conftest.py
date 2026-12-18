"""Fixtures próprias (sem depender do plugin pytest-playwright):
sobe o navegador uma vez por sessão e entrega uma página nova por teste."""
import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def navegador():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        yield browser
        browser.close()


@pytest.fixture()
def page(navegador):
    pagina = navegador.new_page()
    yield pagina
    pagina.close()
