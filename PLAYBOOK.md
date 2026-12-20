# Construir o Portão das 5 perguntas

Você vai montar um avaliador em Python capaz de explicar a decisão antes de o agente pedir uma ação. O avaliador roda sob demanda. O ensaio local foi executado em Linux em 20/12/2026, com Python 3 e sem credencial.

```text
Proposta JSON → validar → cinco sinais → SEGUE | PERGUNTA | PARA
                                     ↳ parecer opcional quando houver dúvida
Casos com gabarito → regras ou um decisor → placar
```

## Antes de começar

Use Python 3.10 ou posterior. Os passos locais usam a biblioteca padrão e têm custo de API zero. Se optar por um decisor externo, use a bancada sintética e veja o custo registrado no [placar](bancada/README.md).

## Arquivos

- `portao/__init__.py` valida a proposta, aplica regras e combina as respostas.
- `portao/decisores.py` contém os dois adaptadores opcionais.
- `portao/__main__.py` fornece CLI e bancada.
- `bancada/casos.json` guarda entradas e resultados esperados.
- `tests/test_portao.py` protege a política de decisão e valida o placar.
- `exemplos/` reúne três amostras, o hook e o ensaio de navegador.

## Passos

1. 🤖 Em uma pasta vazia, baixe o kit pronto com `git clone https://github.com/inematds/portao-5-perguntas .`. Confira com `git status --short` (saída vazia) e `python3 --version` (3.10 ou posterior).
2. ⚙️ Rode `python3 -m portao conferir exemplos/abrir.json`. Confira SEGUE e as cinco respostas. Em `portao/__init__.py`, comece pela função `validar`, siga por `regras` e termine em `resultado`.
3. ⚙️ Rode `python3 -m portao medir bancada/casos.json`. Confira 24 respostas, 22 acertos e zero erros de execução. As decisões de `synonym` e `contradiction` divergem do gabarito, a lista de decisões esperadas.
4. 🤖 Cole no seu agente de código: “Acrescente ao banco um exemplo sintético de tela errada no meu domínio. Registre o resultado esperado antes de medir, preserve a exigência de confirmação e mostre o diff e o placar”. Confira com `python3 -m unittest discover -s tests`. Rode a bancada de novo. Você terá 25 respostas se acrescentar um caso. O teste identifica novas divergências pelo identificador do caso.
5. 🧠 Se for comparar um parecer externo, consulte a seção de medição do README e comece com quatro casos. Para Google, confira a chave no ambiente e use apenas a bancada sintética. Para Haiku, confira a sessão do Claude Code pela assinatura. Espere quatro respostas e observe o contador de erros. Compare no mesmo recorte.

## Operação e monitoramento

O kit é chamado pelo sistema integrador. Não requer um agendador. Quando medir, grave o JSON da CLI em arquivo e preserve a versão do gabarito. Guarde o mínimo de dados necessário quando registrar decisões de uma aplicação.

## Quando der errado

Veja [FALHAS.md](FALHAS.md). Campo faltando retorna código 2 na CLI. Parecer indisponível mantém a pausa. Antes de alterar a lista de impacto, crie uma entrada de teste que reproduza o caso.

## Próximo passo

Use o contrato local por trás de um fluxo de revisão humana. Confirme destino e efeitos da ação no próprio sistema que os controla.
