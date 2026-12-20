# Build the 5-Question Gate

You’ll build a Python evaluator that explains its decision before the agent requests an action. The evaluator runs on demand. The local trial was run on Linux on December 20, 2026, using Python 3 without credentials.

```text
JSON proposal → validate → five signals → SEGUE | PERGUNTA | PARA
                                       ↳ optional second opinion when uncertain
Cases with expected decisions → rules or a decision engine → scorecard
```

## Before you begin

Use Python 3.10 or later. The local steps use the standard library and incur zero API costs. If you choose an external decision engine, use the synthetic benchmark and check the cost recorded in the [scorecard](bancada/README.md).

## Files

- `portao/__init__.py` validates the proposal, applies rules, and combines the answers.
- `portao/decisores.py` contains the two optional adapters.
- `portao/__main__.py` provides the CLI and benchmark.
- `bancada/casos.json` stores inputs and expected results.
- `tests/test_portao.py` guards the decision policy and validates the scorecard.
- `exemplos/` contains three samples, the hook, and the browser trial.

## Steps

1. 🤖 In an empty directory, download the ready-to-use kit with `git clone https://github.com/inematds/portao-5-perguntas .`. Check that `git status --short` produces no output and that `python3 --version` reports 3.10 or later.
2. ⚙️ Run `python3 -m portao conferir exemplos/abrir.json`. Check for `SEGUE` and all five answers. In `portao/__init__.py`, start with the `validar` function, then read `regras` and finish with `resultado`.
3. ⚙️ Run `python3 -m portao medir bancada/casos.json`. Check for 24 responses, 22 correct decisions, and zero runtime errors. The decisions for `synonym` and `contradiction` differ from the expected decisions.
4. 🤖 Paste this into your coding agent. “Add a synthetic example of the wrong screen in my domain to the case set. Record the expected result before running the benchmark, preserve the confirmation requirement, and show the diff and the scorecard.” Check with `python3 -m unittest discover -s tests`. Run the benchmark again. You’ll get 25 responses if you add one case. The test identifies new mismatches by case ID.
5. 🧠 If you want to compare an external second opinion, consult the README’s benchmarking section and start with four cases. For Google, check that the key is set in the environment and use only the synthetic benchmark. For Haiku, verify that the Claude Code session is using the subscription. Expect four responses and check the error count. Use the same four cases for the comparison.

## Operation and monitoring

The integrating system calls the kit on demand, so no scheduler is required. When you run the benchmark, save the CLI’s JSON output to a file and record which version of the expected decisions you used. Keep only the data you need when logging application decisions.

## Troubleshooting

See [FALHAS.md](FALHAS.md). If a field is missing, the CLI exits with code 2. If a second opinion is unavailable, the action stays paused. Before changing the impact list, add a test case that reproduces the issue.

## Next step

Use the local contract to support a human review workflow. Confirm the action’s destination and effects in the system that controls them.