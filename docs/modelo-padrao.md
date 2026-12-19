# Modelo Padrão de Demanda — passagem de bastão

Modelo único para todos os projetos, exercícios e demandas. Quem recebe a
demanda depois de você (dev, QA, PO, suporte) deve entender, em 2 minutos:
**o que era, o que foi feito, como foi validado e o que falta.**

## Estrutura da pasta `docs/` em cada repositório

```
docs/
  demanda-NNN-nome-curto.md    <- o ticket (história + critérios de aceite)
  plano-de-testes.md           <- como a validação foi planejada
  casos-de-teste.md            <- casos + matriz de rastreabilidade
  relatorio-de-execucao.md     <- resultado, evidências, lições
  anexos/                      <- prints, vídeos, planilhas, PDFs
```

## Regras do modelo

1. **Uma demanda = um arquivo** `demanda-NNN-*.md`, numerado em sequência.
2. **Critérios de aceite em checklist** — marcado só quando validado.
3. **Todo critério tem um caso de teste** (matriz de rastreabilidade).
4. **Relatório honesto**: se o CI ficou vermelho no caminho, isso entra no
   relatório com a causa e a correção. Esconder erro quebra a confiança
   de quem recebe.
5. **Anexos nomeados pelo conteúdo**: `anexos/ct01-remover-item.png`,
   nunca `print1.png`.
6. **Status sempre atual** no cabeçalho da demanda: Aberta / Em andamento /
   Em validação / Concluída / Bloqueada (com o motivo).

## Template da demanda (copiar e preencher)

```markdown
# DEMANDA-NNN — Título curto e claro

| Campo | Valor |
|---|---|
| Tipo | Feature / Correção / Exercício / Melhoria |
| Solicitante | quem pediu |
| Responsável | quem executou |
| Próximo na linha | quem recebe depois (dev/QA/PO/suporte) |
| Prioridade | Alta / Média / Baixa |
| Status | Aberta / Em andamento / Em validação / Concluída / Bloqueada |
| Repositório | nome do repo |

## Contexto
Por que isso existe? Qual problema resolve? (2-4 linhas)

## História de usuário
> Como [quem],
> quero [o quê],
> para [qual benefício].

## Critérios de aceite
- [ ] CA1 — ...
- [ ] CA2 — ...

## Fora de escopo
- O que NÃO será feito nesta demanda.

## Implementação
- Arquivos alterados e como funciona, em linguagem simples.
- Commits: `hash` — "mensagem".

## Validação (QA)
- Testes automatizados criados/alterados.
- Resultado da suíte e link do CI.
- Links para plano, casos e relatório.

## Pendências / próximos passos
- O que fica para o próximo da linha, com responsável sugerido.

## Anexos
- Lista dos arquivos em `docs/anexos/` e o que cada um mostra.
```

## Checklist de passagem de bastão (antes de entregar)

- [ ] Status da demanda atualizado
- [ ] Critérios de aceite marcados conforme validação real
- [ ] Suíte verde no CI (badge) ou bloqueio explicado
- [ ] Relatório de execução preenchido
- [ ] Anexos na pasta, nomeados e listados na demanda
- [ ] Pendências escritas, sem depender de conversa de chat
