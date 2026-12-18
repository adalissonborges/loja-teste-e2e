"""Testes E2E da Loja Teste com Playwright — como um usuário de verdade:
abre a página, busca, adiciona ao carrinho, faz checkout e confirma.

Rodar:
  pip install pytest playwright && playwright install chromium
  python3 -m pytest testes/ -v
A loja é servida automaticamente pelo fixture (porta 8000).
"""
import threading
from functools import partial
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

LOJA = Path(__file__).parent.parent / "loja"
URL = "http://localhost:8000"


@pytest.fixture(scope="session", autouse=True)
def servidor():
    handler = partial(SimpleHTTPRequestHandler, directory=str(LOJA))
    httpd = HTTPServer(("localhost", 8000), handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    yield
    httpd.shutdown()


@pytest.fixture()
def loja(page: Page):
    page.goto(URL)
    return page


def adicionar(page: Page, produto: str):
    page.locator(".produto", has_text=produto).get_by_role(
        "button", name="Adicionar ao carrinho").click()


def test_pagina_carrega_com_produtos(loja: Page):
    expect(loja).to_have_title("Loja Teste — QA")
    expect(loja.locator(".produto")).to_have_count(5)


def test_busca_filtra_produtos(loja: Page):
    loja.get_by_label("Buscar produto").fill("teclado")
    expect(loja.locator(".produto")).to_have_count(1)
    expect(loja.locator(".produto")).to_contain_text("Teclado mecânico")


def test_busca_sem_resultado(loja: Page):
    loja.get_by_label("Buscar produto").fill("geladeira")
    expect(loja.get_by_text("Nenhum produto encontrado.")).to_be_visible()


def test_adicionar_ao_carrinho_atualiza_total(loja: Page):
    adicionar(loja, "Teclado mecânico")
    adicionar(loja, "Mouse sem fio")
    expect(loja.locator("#qtd-carrinho")).to_have_text("2")
    expect(loja.locator("#total")).to_have_text("R$ 429,80")


def test_checkout_sem_dados_mostra_erro(loja: Page):
    adicionar(loja, "Mouse sem fio")
    loja.get_by_role("button", name="Finalizar compra").click()
    loja.get_by_role("button", name="Confirmar pedido").click()
    expect(loja.locator("#erro-checkout")).to_contain_text("Preencha nome")


def test_compra_completa_com_cupom(loja: Page):
    # Jornada completa do usuário: busca -> carrinho -> checkout -> confirmação
    loja.get_by_label("Buscar produto").fill("monitor")
    adicionar(loja, "Monitor 24 polegadas")
    loja.get_by_role("button", name="Finalizar compra").click()
    loja.get_by_label("Nome").fill("Adálisson Borges")
    loja.get_by_label("Email").fill("adalisson@exemplo.com")
    loja.get_by_label("Endereço").fill("Riacho Fundo, Brasília - DF")
    loja.get_by_label("Pagamento").select_option("pix")
    loja.get_by_label("Cupom").fill("QA10")
    loja.get_by_role("button", name="Confirmar pedido").click()

    expect(loja.get_by_role("heading", name="Pedido confirmado!")).to_be_visible()
    expect(loja.locator("#numero-pedido")).to_contain_text("PED-")
    # 899,00 com 10% de desconto = 809,10
    expect(loja.locator("#total-pago")).to_have_text("R$ 809,10")
    expect(loja.locator("#nome-cliente")).to_have_text("Adálisson Borges")
    def test_remover_do_carrinho(loja: Page):
            adicionar(loja, "Teclado mecânico")
                adicionar(loja, "Mouse sem fio")
                    loja.locator("#itens-carrinho li", has_text="Teclado").get_by_role(
                            "button", name="Remover").click()
                                expect(loja.locator("#qtd-carrinho")).to_have_text("1")
                                    expect(loja.locator("#total")).to_have_text("R$ 129,90")
