# DEMANDA-001 — Botão "Remover" item do carrinho

| Campo | Valor |
|---|---|
| Tipo | Feature (melhoria de UX) |
| Solicitante | Time de Produto |
| Desenvolvedor | Adálisson Borges |
| QA | Adálisson Borges |
| Prioridade | Alta |
| Status | Concluída ✅ |
| Repositório | loja-teste-e2e |

## Contexto

Hoje o cliente que adiciona um produto por engano não consegue tirá-lo do
carrinho: a única saída é recarregar a página e começar a compra do zero.
Isso gera abandono de carrinho e reclamação.

## História de usuário

> Como cliente da loja,
> quero remover um item específico do meu carrinho,
> para corrigir um engano sem perder os outros itens que já escolhi.

## Critérios de aceite

- [x] **CA1** — Cada item do carrinho exibe um botão "Remover".
- [x] **CA2** — Ao clicar em "Remover", somente aquele item sai do carrinho;
      os demais permanecem.
- [x] **CA3** — A quantidade de itens do carrinho é atualizada na hora.
- [x] **CA4** — O valor total é recalculado na hora.
- [x] **CA5** — Se o carrinho ficar vazio, o botão "Finalizar compra"
      volta a ficar desabilitado.
- [x] **CA6** — A remoção não recarrega a página.

## Fora de escopo

- Alterar a quantidade de um mesmo item (+/−).
- Desfazer a remoção (toast com "Desfazer").
- Persistir o carrinho entre visitas.

## Implementação

- `loja/index.html`, função `renderCarrinho()`: cada item passou a renderizar
  `<button data-remover="${i}">Remover</button>`; o clique faz
  `carrinho.splice(índice, 1)` e chama `renderCarrinho()` novamente,
  atualizando lista, quantidade, total e estado do checkout.
- Commit: `a3a5873` — "Adiciona botão Remover no carrinho".

## Validação (QA)

- Teste automatizado E2E: `test_remover_do_carrinho`
  (`testes/test_loja.py`) — adiciona Teclado mecânico + Mouse sem fio,
  remove o teclado e confere quantidade = 1 e total = R$ 129,90.
- Suíte completa: 7 testes, todos passando no GitHub Actions.
- Detalhes em [plano-de-testes.md](plano-de-testes.md) e
  [casos-de-teste.md](casos-de-teste.md).
