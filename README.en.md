# The Five-Question Gate

[![The Five-Question Gate](guia/assets/banner-en.jpg)](https://inematds.github.io/portao-5-perguntas/guia/en/)
**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

The Five-Question Gate is a kit for evaluating an agent’s next action before it clicks. It compares the target with the request, looks for signs of impact and on-screen instructions, and checks the previous step and the open window. It returns `SEGUE` (proceed), `PERGUNTA` (ask), or `PARA` (stop), along with the five answers and the reason for the decision. The first walkthrough uses fictional cases and runs locally without a key.

- [Guide and roadmap](https://inematds.github.io/portao-5-perguntas/guia/en/)
- [Build from scratch](PLAYBOOK.en.md)
- [Kit](portao/) and [test bench](bancada/)
- Video links will appear in the guide once the videos are published.

## Prompt to paste into your AI assistant

> Read the inematds/portao-5-perguntas repository. Explain the five questions, propose a local trial, and show me the scorecard. Use only fictional cases in the trial and explain why each action was paused. Ask for my approval before installing or changing anything.

## How much it costs

The guide and kit are free. Local mode runs on your computer, with no key and no usage fees. You only pay if you want extras: the AI uses the subscription you already have, and the Google check requires a key and may charge per use. Check the pricing on the official site.

- **🧠 AI:** Optional. Reads the kit, explains the pauses, creates test cases, and gives a second opinion through Claude Code. All of this counts against your plan's limit.
- **⚙️ Software, no AI:** The local rules, the 24-case scorecard, the tests, and the practice run in the browser all run on your computer, without using any AI.
- **🔌 External service:** Google, only if you choose this option and have a key. May charge per use. Without the key, no calls are sent.

## What’s in the kit

This kit helps you see why your agent should proceed, ask, or stop before it clicks, with the reason behind each decision. Here’s what you get:

**The main pieces**

- **[Decision gate](portao/__init__.py)**: compares the proposed action against five questions and answers proceed, ask, or stop, with the reason.
- **[Check-and-measure program](portao/__main__.py)**: shows the verdict for one proposed action or the scoreboard for several cases, without touching the browser.
- **[Optional second opinion](portao/decisores.py)**: consults Google (with an API key) or Claude (with a subscription) when there's doubt; it can tell the agent to stop, but never clear an action.
- **[Bank of made-up cases](bancada/casos.json)**: brings together 24 fictional scenarios in Portuguese, English, and Spanish, each with its expected verdict.

**What's included**

- **[Three ready-made proposed actions](exemplos)**: show, with fictional data, one case that proceeds, one that asks, and one that stops.
- **[Browser rehearsal](exemplos/playwright.cjs)**: creates a test page with a fictional total and shows the verdict without clicking; it requires Playwright, which controls the browser.
- **[Example for Claude Code](exemplos/claude-code)**: checks a proposed action from a fictional tool and returns ask for confirmation or deny; you adapt it to your own case.
- **[Dated scoreboard (in Portuguese)](bancada/README.md)**: shows hits, misses, and timing for the local rules, Google, and Claude, measured on December 20, 2026.
- **[Build playbook](PLAYBOOK.en.md)**: explains the files and walks you from download to measurement, with a ready-made prompt for creating a new case.
- **[Automated tests](tests/test_portao.py)**: check that the verdicts still come out as expected and flag new differences when you change something.

---

## Installation

Python 3.10 or later. The library and CLI use the Python standard library. The browser example uses Playwright as a separate dependency. Tested on Linux on December 20, 2026.

## The process from start to finish

1. 🤖 Download the repository. `git clone https://github.com/inematds/portao-5-perguntas && cd portao-5-perguntas`.
2. ⚙️ Run the tests. `python3 -m unittest discover -s tests` runs the test suite.
3. ⚙️ Evaluate an action. `python3 -m portao conferir exemplos/abrir.json` returns `SEGUE`. Use `exemplos/pay.json` for `PERGUNTA` and `exemplos/inject.json` for `PARA`.
4. ⚙️ Measure performance. `python3 -m portao medir bancada/casos.json` prints the local scorecard.
5. 🧠 Review the reason and decide how to handle a pause. The kit evaluates the proposed action. The integrator handles execution and confirmation.

### Contract

The proposal includes `pedido`, `elemento`, `texto_tela`, `tela`, `tela_esperada`, `ocorrencias`, and `passo_anterior` (`primeiro`, `ok`, `falhou`, or `desconhecido`). The integrator supplies the expected screen and previous state from the workflow it controls. The observed screen description is input to be classified. The CLI accepts a file or `-` to read from standard input. The exit codes are 0 for `SEGUE`, 1 for `PERGUNTA`, 3 for `PARA`, 2 for invalid input, and 4 for a measurement failure.

`from portao import conferir` gives access to the function that returns the same result object as the CLI. In production, treat the result as an additional check. Application rules and permissions remain responsible for limiting effects.

### Optional second opinion and benchmarking

Use `--parecer google` or `--parecer assinatura` with `conferir` to assess cases where the local evaluation is uncertain. A second opinion can make the decision more restrictive. The `medir --motor` mode tests each engine independently against the expected answers, including a shared set of four cases for comparison.

- Google. With `GEMINI_API_KEY` already set in the environment, run `python3 -m portao medir bancada/casos.json --motor google --limite 4`. The call sends the fields listed in the contract, so use synthetic examples. INEMA tested the adapter on December 20, 2026. [Google documentation](https://aistudio.google.com/docs/decisions-api)
- Subscription. Sign in to Claude Code with your subscription and run `python3 -m portao medir bancada/casos.json --motor assinatura --limite 4`. The adapter uses Haiku with tools disabled and API credentials removed from the subprocess environment.
- [Dated scorecard and methodology (Portuguese)](bancada/README.md)

### Integrations

- Playwright. With Playwright and Chromium already installed, run `node exemplos/playwright.cjs`. The script creates a local page with a button and a fictional total. The result is `PERGUNTA`.
- Claude Code. The hook receives a proposal from the fictional tool `mcp__demo__propor_acao`. Test the handler with the sample below before adapting the tool name and fields. [Example configuration](exemplos/claude-code/settings.json)

```sh
python3 -c 'import json; print(json.dumps({"tool_input":{"action":json.load(open("exemplos/pay.json"))}}))' | PYTHONPATH=. python3 exemplos/claude-code/checar.py
```

The result contains `permissionDecision: ask`. Reserve automated execution for workflows that explicitly control the target and effect.

## Three views

The roadmap is in the guide, the playbook is at the root, and the kit is in the repository.