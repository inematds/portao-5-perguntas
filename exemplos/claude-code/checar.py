"""PreToolUse para uma ferramenta de demonstração que recebe uma proposta em action."""
import json
import sys

from portao import conferir


def main():
    try:
        action = json.load(sys.stdin)["tool_input"]["action"]
        r = conferir(action)
        if r["decisao"] == "SEGUE":
            print("{}")
            return
        decide = {"PERGUNTA": "ask", "PARA": "deny"}[r["decisao"]]
        motivo = r["motivo"]
    except (TypeError, KeyError, ValueError):
        decide, motivo = "deny", "A ferramenta não forneceu uma proposta válida."
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": decide,
        "permissionDecisionReason": motivo,
    }}, ensure_ascii=False))


if __name__ == "__main__":
    main()
