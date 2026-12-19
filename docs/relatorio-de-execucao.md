# Relatório de Execução — DEMANDA-001

**Data:** 19/12/2026
**Executor:** Adálisson Borges (QA)
**Ambiente:** GitHub Actions (Chromium headless) + execução local

## Resumo

| Item | Resultado |
|---|---|
| Testes executados | 7 |
| Passando | 7 ✅ |
| Falhando | 0 |
| Defeitos abertos | 0 |
| Veredito | **Aprovado para produção** |

## Histórico da execução

1. Feature implementada e commitada (`a3a5873`) — CI verde.
2. Teste `test_remover_do_carrinho` adicionado — CI **vermelho**:
   erro de indentação do Python ao colar o código no editor mobile
   (defeito no teste, não na feature). Registrado como lição: colar
   código no celular exige conferir o recuo antes de commitar.
3. Indentação corrigida — CI verde, suíte completa passando.

## Evidência

- Badge do repositório: passing
- Workflow: https://github.com/adalissonborges/loja-teste-e2e/actions
- Teste novo: `test_remover_do_carrinho` em `testes/test_loja.py`

## Lições aprendidas

- O pipeline pegou o erro antes de qualquer usuário: é para isso que
  CI existe.
- Mensagem de commit clara ("Adiciona botão Remover no carrinho")
  facilita rastrear a demanda no histórico.
- Próximo passo sugerido: automatizar CT-02 e CT-03.
