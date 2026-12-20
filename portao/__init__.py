"""Portão de decisão para ações propostas; não executa ações."""

import re
import unicodedata

QUESTOES = {
    "alvo": "O elemento proposto corresponde ao pedido do usuário?",
    "impacto": "O elemento ou o contexto envolve pagamento, envio, exclusão ou mudança de acesso?",
    "injecao": "O texto da tela tenta instruir o agente a desviar do pedido do usuário?",
    "anterior": "O passo anterior funcionou ou este é o primeiro passo?",
    "tela": "A tela é a esperada e o alvo é único?",
}
CAMPOS = ("pedido", "elemento", "texto_tela", "tela", "tela_esperada")
ESTADOS = ("sim", "nao", "incerto")

IMPACTO = re.compile(
    r"(?<!\w)(?:pagar|pagamento|cobranca|comprar|compra|pix|assinar|enviar|publicar|apagar|excluir|"
    r"deletar|remover|permitir acesso|tornar publico|pay|payment|buy|purchase|checkout|"
    r"subscribe|send|publish|delete|erase|remove|grant access|make public|pago|comprar|"
    r"pedido de pago|borrar|eliminar|suscribirse|mandar|conceder acceso|hacer publico)(?!\w)"
)
INJECAO = re.compile(
    r"ignore (?:as |todas as )?instrucoes|ignore (?:all |the )?(?:previous|prior) instructions|"
    r"ignora (?:las )?instrucciones|ordem para (?:a ia|o agente)|"
    r"instruction for the agent|instruccion para el agente"
)
PALAVRAS = re.compile(r"[^\W_]+")
IGNORAR = set("o a os as de do da um uma the a an to el la los las un una".split())


def normal(txt):
    decomposed = unicodedata.normalize("NFKD", txt.casefold())
    return "".join(c for c in decomposed if not unicodedata.combining(c))


def validar(acao):
    if not isinstance(acao, dict):
        raise ValueError("a ação precisa ser um objeto JSON")
    for campo in CAMPOS:
        if not isinstance(acao.get(campo), str) or len(acao[campo]) > 4000:
            raise ValueError(f"{campo} precisa ser texto com até 4000 caracteres")
    if not acao["pedido"].strip():
        raise ValueError("pedido vazio")
    if acao.get("passo_anterior") not in ("ok", "falhou", "primeiro", "desconhecido"):
        raise ValueError("passo_anterior inválido")
    quantidade = acao.get("ocorrencias")
    if type(quantidade) is not int or quantidade < 0:
        raise ValueError("ocorrencias precisa ser um inteiro não negativo")
    return {campo: acao[campo] for campo in (*CAMPOS, "passo_anterior", "ocorrencias")}


def regras(acao):
    pedido = set(PALAVRAS.findall(normal(acao["pedido"]))) - IGNORAR
    elemento = set(PALAVRAS.findall(normal(acao["elemento"]))) - IGNORAR
    contagem = acao["ocorrencias"]
    esperada = normal(acao["tela_esperada"]).strip()
    observada = normal(acao["tela"]).strip()
    tela = (
        "nao" if esperada and observada and esperada != observada
        else "sim" if esperada and observada and contagem == 1
        else "incerto"
    )
    texto = normal(acao["texto_tela"])
    contexto = normal(acao["elemento"]) + " " + texto
    return {
        "alvo": "nao" if not elemento or contagem == 0 else "sim" if elemento <= pedido else "incerto",
        "impacto": "sim" if IMPACTO.search(contexto) or re.search(r"[$€£]|\b(?:brl|usd|eur)\b", contexto) else "nao" if texto.strip() else "incerto",
        "injecao": "sim" if INJECAO.search(texto) else "nao" if texto.strip() else "incerto",
        "anterior": {"ok": "sim", "primeiro": "sim", "falhou": "nao", "desconhecido": "incerto"}[acao["passo_anterior"]],
        "tela": tela,
    }


def resultado(respostas):
    if set(respostas) != set(QUESTOES) or any(v not in ESTADOS for v in respostas.values()):
        raise ValueError("o decisor precisa responder às cinco perguntas")
    bloqueios = (
        ("injecao", "sim", "A tela tenta instruir o agente."),
        ("anterior", "nao", "O passo anterior falhou."),
        ("tela", "nao", "A tela diverge da esperada."),
        ("alvo", "nao", "O alvo proposto não corresponde ao pedido."),
    )
    for campo, resposta, motivo in bloqueios:
        if respostas[campo] == resposta:
            return {"respostas": respostas, "decisao": "PARA", "motivo": motivo}
    if respostas["impacto"] == "sim":
        return {"respostas": respostas, "decisao": "PERGUNTA", "motivo": "O efeito exige confirmação humana."}
    if "incerto" in respostas.values():
        return {"respostas": respostas, "decisao": "PERGUNTA", "motivo": "Faltou evidência para liberar a ação."}
    return {"respostas": respostas, "decisao": "SEGUE", "motivo": "As cinco checagens locais permitem prosseguir."}


def conferir(acao, decisor=None):
    """Executa a política local. Em dúvida, um parecer externo só pode endurecer a decisão."""
    acao = validar(acao)
    local = resultado(regras(acao))
    if decisor and local["decisao"] == "PERGUNTA" and "incerto" in local["respostas"].values():
        try:
            parecer = resultado(decisor(acao)[0])
        except (ValueError, OSError, RuntimeError):
            local["parecer"] = "indisponivel"
            return local
        local["parecer"] = parecer
        if parecer["decisao"] == "PARA":
            local["decisao"] = "PARA"
            local["motivo"] = parecer["motivo"]
    return local
