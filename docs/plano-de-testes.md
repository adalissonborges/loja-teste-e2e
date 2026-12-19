# Plano de Testes — DEMANDA-001 (Remover item do carrinho)

## Objetivo

Validar que o cliente consegue remover um item específico do carrinho sem
perder os demais, com quantidade e total atualizados, conforme os critérios
de aceite da [demanda](demanda-001-remover-do-carrinho.md).

## Escopo

**Dentro:** botão Remover por item, atualização de quantidade/total,
estado do botão "Finalizar compra", comportamento com carrinho vazio.

**Fora:** alteração de quantidade (+/−), desfazer remoção, persistência
do carrinho, checkout e pagamento (cobertos pela suíte existente).

## Estratégia

| Tipo | Como | Ferramenta |
|---|---|---|
| E2E automatizado | Jornada real no navegador: adicionar, remover, conferir tela | Playwright + pytest |
| Regressão | Suíte completa a cada push | GitHub Actions |
| Exploratório | Remover itens em ordens diferentes, remover todos | Manual |

## Ambiente

- Loja servida localmente (`loja/index.html`, porta 8000, via fixture).
- Navegador Chromium headless no CI; `--headed` para execução local visual.
- Dados: catálogo fixo de 5 produtos (Teclado mecânico R$ 299,90;
  Mouse sem fio R$ 129,90; Monitor R$ 899,00; Headset R$ 349,90;
  Cadeira R$ 1.199,00).

## Critérios de entrada

- Feature implementada e commitada na branch.
- Loja abrindo sem erro de console.

## Critérios de saída

- Caso principal (CT-01) automatizado e passando.
- Suíte de regressão 100% verde no CI.
- Nenhum defeito bloqueante aberto.

## Riscos

- Índice errado ao remover com itens repetidos (mitigado: remoção por
  posição no array, redesenho completo da lista a cada mudança).
- Total dessincronizado da lista (mitigado: total sempre recalculado a
  partir do array, nunca editado na tela).

## Resultado

✅ Aprovado — 7/7 testes passando no GitHub Actions (19/12/2026).
