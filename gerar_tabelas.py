"""Gera o README.md da atividade "Prática - Conectivos Lógicos".

As tabelas-verdade são calculadas (não digitadas), percorrendo todas as
combinações de V/F das proposições, na ordem convencional (V primeiro).
"""
from itertools import product
from pathlib import Path

# Conectivos
def e(a, b):  return a and b          # ∧  conjunção
def ou(a, b): return a or b           # ∨  disjunção (inclusiva)
def se(a, b): return (not a) or b     # →  condicional
def sse(a, b): return a == b          # ↔  bicondicional
def nao(a):   return not a            # ¬  negação


def vf(x):
    return "V" if x else "F"


# Cada exercício: frase, dicionário de proposições, fórmula (texto),
# colunas (rótulo, função das proposições) — a última coluna é o resultado.
EXERCICIOS = [
    {
        "frase": "Eu estudei para a prova e fiz todos os exercícios.",
        "props": {"P": "Eu estudei para a prova", "Q": "Eu fiz todos os exercícios"},
        "formula": "P ∧ Q",
        "cols": [("P ∧ Q", lambda P, Q: e(P, Q))],
    },
    {
        "frase": "Eu vou ao cinema ou fico em casa assistindo séries.",
        "props": {"P": "Eu vou ao cinema", "Q": "Eu fico em casa assistindo séries"},
        "formula": "P ∨ Q",
        "cols": [("P ∨ Q", lambda P, Q: ou(P, Q))],
    },
    {
        "frase": "Se eu acordar cedo, então conseguirei pegar o ônibus.",
        "props": {"P": "Eu acordo cedo", "Q": "Eu consigo pegar o ônibus"},
        "formula": "P → Q",
        "cols": [("P → Q", lambda P, Q: se(P, Q))],
    },
    {
        "frase": "Se eu estudar muito, então passarei na prova e ganharei um presente.",
        "props": {
            "P": "Eu estudo muito",
            "Q": "Eu passo na prova",
            "R": "Eu ganho um presente",
        },
        "formula": "P → (Q ∧ R)",
        "cols": [
            ("Q ∧ R", lambda P, Q, R: e(Q, R)),
            ("P → (Q ∧ R)", lambda P, Q, R: se(P, e(Q, R))),
        ],
    },
    {
        "frase": "Eu vou jogar videogame ou vou estudar lógica de programação.",
        "props": {
            "P": "Eu vou jogar videogame",
            "Q": "Eu vou estudar lógica de programação",
        },
        "formula": "P ∨ Q",
        "cols": [("P ∨ Q", lambda P, Q: ou(P, Q))],
    },
    {
        "frase": "Eu comi pizza e tomei refrigerante.",
        "props": {"P": "Eu comi pizza", "Q": "Eu tomei refrigerante"},
        "formula": "P ∧ Q",
        "cols": [("P ∧ Q", lambda P, Q: e(P, Q))],
    },
    {
        "frase": "Se eu tiver dinheiro, então viajarei nas férias.",
        "props": {"P": "Eu tenho dinheiro", "Q": "Eu viajo nas férias"},
        "formula": "P → Q",
        "cols": [("P → Q", lambda P, Q: se(P, Q))],
    },
    {
        "frase": "Eu lerei um livro se e somente se terminar meu trabalho.",
        "props": {"P": "Eu leio um livro", "Q": "Eu termino meu trabalho"},
        "formula": "P ↔ Q",
        "cols": [("P ↔ Q", lambda P, Q: sse(P, Q))],
    },
]


def tabela(ex):
    nomes = list(ex["props"])
    cab = nomes + [rotulo for rotulo, _ in ex["cols"]]
    linhas = ["| " + " | ".join(cab) + " |", "|" + "|".join(":---:" for _ in cab) + "|"]
    resultados = []
    for valores in product([True, False], repeat=len(nomes)):
        calc = [f(*valores) for _, f in ex["cols"]]
        resultados.append(calc[-1])
        celulas = [vf(v) for v in valores] + [vf(c) for c in calc]
        linhas.append("| " + " | ".join(celulas) + " |")
    return "\n".join(linhas), resultados


def main():
    partes = [
        "# Prática – Conectivos Lógicos\n",
        "Representação lógica de frases em português com conectivos "
        "(∧ conjunção, ∨ disjunção, → condicional, ↔ bicondicional) e as "
        "respectivas tabelas-verdade, com todas as combinações de "
        "verdadeiro (V) e falso (F).\n",
        "> As tabelas deste arquivo são geradas por `gerar_tabelas.py` "
        "(`python gerar_tabelas.py`).\n",
    ]
    for i, ex in enumerate(EXERCICIOS, 1):
        tab, res = tabela(ex)
        n = len(ex["props"])
        assert len(res) == 2 ** n, "número de linhas diferente de 2^n"
        partes.append(f"## {i}. {ex['frase']}\n")
        partes.append("**Proposições:**\n")
        for letra, texto in ex["props"].items():
            partes.append(f"- **{letra}**: {texto}")
        partes.append(f"\n**Representação lógica:** `{ex['formula']}`\n")
        partes.append(tab + "\n")

    partes.append(
        "## Observações\n\n"
        "- O \"ou\" das frases 2 e 5 foi interpretado como **disjunção inclusiva** (∨): "
        "é verdadeiro se ao menos uma das partes for verdadeira, inclusive as duas.\n"
        "- O condicional **P → Q** só é falso quando P é verdadeiro e Q é falso.\n"
        "- O bicondicional **P ↔ Q** é verdadeiro quando P e Q têm o mesmo valor lógico.\n"
        "- Na frase 4, os parênteses importam: \"passarei na prova **e** ganharei um presente\" "
        "forma o consequente, logo `P → (Q ∧ R)` (e não `(P → Q) ∧ R`).\n"
    )
    Path(__file__).with_name("README.md").write_text("\n".join(partes), encoding="utf-8")


if __name__ == "__main__":
    main()
