# Casos de Teste — DEMANDA-001 (Remover item do carrinho)

## CT-01 — Remover um item mantendo os demais (principal, automatizado)

**Pré-condição:** loja aberta, carrinho vazio.

| Passo | Ação | Resultado esperado |
|---|---|---|
| 1 | Adicionar "Teclado mecânico" | Carrinho: 1 item, total R$ 299,90 |
| 2 | Adicionar "Mouse sem fio" | Carrinho: 2 itens, total R$ 429,80 |
| 3 | Clicar em "Remover" no item Teclado mecânico | Teclado sai da lista; mouse permanece |
| 4 | Conferir quantidade e total | Quantidade = 1; total = R$ 129,90 |

**Automação:** `test_remover_do_carrinho` em `testes/test_loja.py` ✅

## CT-02 — Remover todos os itens (exploratório)

| Passo | Ação | Resultado esperado |
|---|---|---|
| 1 | Adicionar 2 produtos | Quantidade = 2 |
| 2 | Remover os dois, um a um | Lista vazia, quantidade = 0, total R$ 0,00 |
| 3 | Conferir "Finalizar compra" | Botão desabilitado (CA5) |

## CT-03 — Remover o mesmo produto adicionado duas vezes (exploratório)

| Passo | Ação | Resultado esperado |
|---|---|---|
| 1 | Adicionar "Mouse sem fio" 2x | Quantidade = 2, total R$ 259,80 |
| 2 | Remover uma das ocorrências | Resta 1 mouse, total R$ 129,90 |

## CT-04 — Remoção não afeta busca nem catálogo (exploratório)

| Passo | Ação | Resultado esperado |
|---|---|---|
| 1 | Buscar "teclado" e adicionar | 1 produto na lista, carrinho = 1 |
| 2 | Remover o item do carrinho | Busca e catálogo intactos; carrinho = 0 |

## Matriz de rastreabilidade

| Critério de aceite | Caso(s) |
|---|---|
| CA1 — botão por item | CT-01 |
| CA2 — remove só o item | CT-01, CT-03 |
| CA3 — quantidade atualiza | CT-01, CT-02 |
| CA4 — total recalcula | CT-01, CT-02, CT-03 |
| CA5 — checkout desabilita vazio | CT-02 |
| CA6 — sem recarregar a página | CT-01 (E2E sem reload) |
