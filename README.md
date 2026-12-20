# Portão das 5 perguntas

[![Portão das 5 perguntas](guia/assets/banner.jpg)](https://inematds.github.io/portao-5-perguntas/guia/)
**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O Portão das 5 perguntas é um kit para avaliar a próxima ação de um agente, antes do clique. Ele compara o alvo com o pedido, procura sinais de impacto e de instruções na tela, e confere a etapa anterior e a janela aberta. Você recebe SEGUE, PERGUNTA ou PARA com as cinco respostas e o motivo. A primeira experiência usa casos inventados e roda localmente sem chave.

- [Guia e roadmap](https://inematds.github.io/portao-5-perguntas/guia/)
- [Construir do zero](PLAYBOOK.md)
- [Kit](portao/) e [bancada](bancada/)
- Vídeo: a área do guia recebe os links quando publicados.

## Pedido para colar na sua IA

> Leia o repositório inematds/portao-5-perguntas. Explique as cinco perguntas, proponha um ensaio em modo local e me mostre o placar. Use somente casos fictícios no ensaio e apresente o motivo de cada pausa. Peça meu sim antes de instalar ou alterar algo.

---

## Instalação técnica

Python 3.10 ou posterior. A biblioteca e a CLI usam a biblioteca padrão. O exemplo de navegador usa o Playwright separadamente. Testado em Linux em 20/12/2026.

## O processo, do início ao fim

1. 🤖 Baixar. `git clone https://github.com/inematds/portao-5-perguntas && cd portao-5-perguntas`.
2. ⚙️ Testar. `python3 -m unittest discover -s tests` roda a suíte.
3. ⚙️ Avaliar. `python3 -m portao conferir exemplos/abrir.json` devolve SEGUE. Use `exemplos/pay.json` para PERGUNTA e `exemplos/inject.json` para PARA.
4. ⚙️ Medir. `python3 -m portao medir bancada/casos.json` imprime o placar local.
5. 🧠 Analisar o motivo e decidir como encaminhar uma pausa. O kit avalia a proposta. A operação e a confirmação ficam com o integrador.

### Contrato

A proposta traz `pedido`, `elemento`, `texto_tela`, `tela`, `tela_esperada`, `ocorrencias` e `passo_anterior` (`primeiro`, `ok`, `falhou` ou `desconhecido`). O integrador fornece tela esperada e estado anterior a partir do fluxo que controla. A descrição observada da tela é dado a classificar. A CLI aceita arquivo ou `-` para ler da entrada padrão. Os códigos são 0 SEGUE, 1 PERGUNTA, 3 PARA, 2 entrada inválida e 4 falha em medição.

`from portao import conferir` retorna o objeto da CLI. Em produção, trate o resultado como uma checagem adicional. Regras de aplicação e permissões continuam responsáveis por limitar efeitos.

### Parecer opcional e medição

Use `--parecer google` ou `--parecer assinatura` em `conferir` para avaliar casos localmente incertos. Um parecer pode endurecer a pausa. O modo `medir --motor` testa cada motor isolado contra o gabarito, inclusive no conjunto de quatro casos comuns para comparação.

- Google. Com `GEMINI_API_KEY` já no ambiente, rode `python3 -m portao medir bancada/casos.json --motor google --limite 4`. A chamada envia os campos enumerados no contrato, por isso use exemplos sintéticos. Adaptador testado pelo INEMA em 20/12/2026. [Documentação do Google](https://aistudio.google.com/docs/decisions-api)
- Assinatura. Faça login no Claude Code pela assinatura e rode `python3 -m portao medir bancada/casos.json --motor assinatura --limite 4`. O adaptador usa Haiku, sem ferramentas e com credenciais de API removidas do subprocesso.
- [Placar datado e método](bancada/README.md)

### Integrações

- Playwright. Com o Playwright e o Chromium já instalados, rode `node exemplos/playwright.cjs`. A página é criada localmente com um botão e um total fictício. Você recebe PERGUNTA.
- Claude Code. Veja [a configuração de exemplo](exemplos/claude-code/settings.json). O hook recebe uma proposta da ferramenta fictícia `mcp__demo__propor_acao`. Teste o handler com a amostra abaixo antes de adaptar o nome da ferramenta e os campos.

```sh
python3 -c 'import json; print(json.dumps({"tool_input":{"action":json.load(open("exemplos/pay.json"))}}))' | PYTHONPATH=. python3 exemplos/claude-code/checar.py
```

O resultado contém `permissionDecision: ask`. Reserve a automação da execução para fluxos com controle explícito de destino e efeito.

## Três visões

Roadmap no guia, playbook na raiz e kit no repositório.
