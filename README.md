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

## Quanto custa

O guia e o kit são gratuitos. O modo local roda no seu computador, sem chave e sem cobrança por uso. Só paga quem quiser extras: a IA usa a assinatura que você já tem, e a consulta ao Google pede uma chave e pode cobrar por uso. Confira o preço no site oficial.

- **🧠 IA:** Opcional. Lê o kit, explica as pausas, cria casos de teste e dá uma segunda opinião pelo Claude Code. Tudo isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** As regras locais, o placar dos 24 casos, os testes e o ensaio no navegador rodam no seu computador, sem gastar IA.
- **🔌 Serviço externo:** Google, só se você escolher essa opção e tiver uma chave. Pode cobrar por uso. Sem a chave, nenhuma chamada é enviada.

## O que vem no kit

Este kit serve para você ver por que seu agente deve seguir, perguntar ou parar antes do clique, com o motivo de cada decisão. Para isso, você recebe:

**As peças principais**

- **[Portão de decisão](portao/__init__.py)**: compara a ação proposta com cinco perguntas e responde segue, pergunta ou para, com o motivo.
- **[Programa de conferir e medir](portao/__main__.py)**: mostra a decisão de uma proposta ou o placar de vários casos, sem tocar no navegador.
- **[Segunda opinião opcional](portao/decisores.py)**: consulta o Google (com chave) ou o Claude (por assinatura) quando há dúvida; pode mandar parar, nunca liberar.
- **[Banco de casos inventados](bancada/casos.json)**: reúne 24 situações fictícias em português, inglês e espanhol, cada uma com a decisão esperada.

**O que vem junto**

- **[Três propostas prontas](exemplos)**: mostram, com dados fictícios, um caso que segue, um que pergunta e um que para.
- **[Ensaio no navegador](exemplos/playwright.cjs)**: cria uma página de teste com total fictício e mostra a decisão sem clicar; pede o Playwright, que controla o navegador.
- **[Exemplo para o Claude Code](exemplos/claude-code)**: confere a proposta de uma ferramenta fictícia e devolve pedir confirmação ou negar; você adapta ao seu caso.
- **[Placar datado](bancada/README.md)**: mostra acertos, erros e tempo das regras locais, do Google e do Claude, medidos em 20/12/2026.
- **[Playbook de construção](PLAYBOOK.md)**: explica os arquivos e guia você do download à medição, com um pedido pronto para criar um caso novo.
- **[Testes automáticos](tests/test_portao.py)**: conferem se as decisões continuam como esperado e apontam novas diferenças quando você muda algo.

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
