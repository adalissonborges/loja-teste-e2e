# Loja Teste E2E — testando como usuário

![Testes](https://github.com/adalissonborges/loja-teste-e2e/actions/workflows/testes.yml/badge.svg)

Uma lojinha online de mentira (HTML + JavaScript puro, sem backend) e uma suíte
**Playwright** que testa a jornada completa como um usuário de verdade:
abre a página, busca produto, adiciona ao carrinho, preenche o checkout,
aplica cupom e confirma o pedido — clicando e digitando igual gente.

## A loja

Catálogo com 5 produtos, busca com filtro, carrinho com total, checkout com
validação (nome, email, endereço), cupom `QA10` = 10% de desconto e tela de
confirmação com número do pedido.

Para ver no navegador:

```bash
python3 -m http.server 8000 --directory loja
# http://localhost:8000
```

## Os testes (6 cenários)

1. Página carrega com os 5 produtos
2. Busca filtra os produtos
3. Busca sem resultado mostra mensagem
4. Adicionar ao carrinho atualiza quantidade e total (299,90 + 129,90 = 429,80)
5. Checkout sem dados mostra erro de validação
6. **Compra completa com cupom**: busca "monitor", adiciona, checkout, Pix,
   cupom QA10 e confirma — total de R$ 809,10 (899,00 − 10%)

## Como rodar

```bash
pip install pytest playwright
playwright install chromium
python3 -m pytest testes/ -v
```

Quer ver o navegador trabalhando? `python3 -m pytest testes/ -v --headed`
(precisa do plugin pytest-playwright: `pip install pytest-playwright`).

## Ideias para praticar

- Testar email inválido no checkout
- Adicionar o mesmo produto duas vezes e conferir o total
- Cupom inválido não pode dar desconto
- Remover item do carrinho (primeiro você implementa o botão, depois o teste)
- Rodar em outro navegador: `--browser firefox` (com pytest-playwright)
