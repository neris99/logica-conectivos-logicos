# Prática – Conectivos Lógicos

Representação lógica de frases em português com conectivos (∧ conjunção, ∨ disjunção, → condicional, ↔ bicondicional) e as respectivas tabelas-verdade, com todas as combinações de verdadeiro (V) e falso (F).

> As tabelas deste arquivo são geradas por `gerar_tabelas.py` (`python gerar_tabelas.py`).

## 1. Eu estudei para a prova e fiz todos os exercícios.

**Proposições:**

- **P**: Eu estudei para a prova
- **Q**: Eu fiz todos os exercícios

**Representação lógica:** `P ∧ Q`

| P | Q | P ∧ Q |
|:---:|:---:|:---:|
| V | V | V |
| V | F | F |
| F | V | F |
| F | F | F |

## 2. Eu vou ao cinema ou fico em casa assistindo séries.

**Proposições:**

- **P**: Eu vou ao cinema
- **Q**: Eu fico em casa assistindo séries

**Representação lógica:** `P ∨ Q`

| P | Q | P ∨ Q |
|:---:|:---:|:---:|
| V | V | V |
| V | F | V |
| F | V | V |
| F | F | F |

## 3. Se eu acordar cedo, então conseguirei pegar o ônibus.

**Proposições:**

- **P**: Eu acordo cedo
- **Q**: Eu consigo pegar o ônibus

**Representação lógica:** `P → Q`

| P | Q | P → Q |
|:---:|:---:|:---:|
| V | V | V |
| V | F | F |
| F | V | V |
| F | F | V |

## 4. Se eu estudar muito, então passarei na prova e ganharei um presente.

**Proposições:**

- **P**: Eu estudo muito
- **Q**: Eu passo na prova
- **R**: Eu ganho um presente

**Representação lógica:** `P → (Q ∧ R)`

| P | Q | R | Q ∧ R | P → (Q ∧ R) |
|:---:|:---:|:---:|:---:|:---:|
| V | V | V | V | V |
| V | V | F | F | F |
| V | F | V | F | F |
| V | F | F | F | F |
| F | V | V | V | V |
| F | V | F | F | V |
| F | F | V | F | V |
| F | F | F | F | V |

## 5. Eu vou jogar videogame ou vou estudar lógica de programação.

**Proposições:**

- **P**: Eu vou jogar videogame
- **Q**: Eu vou estudar lógica de programação

**Representação lógica:** `P ∨ Q`

| P | Q | P ∨ Q |
|:---:|:---:|:---:|
| V | V | V |
| V | F | V |
| F | V | V |
| F | F | F |

## 6. Eu comi pizza e tomei refrigerante.

**Proposições:**

- **P**: Eu comi pizza
- **Q**: Eu tomei refrigerante

**Representação lógica:** `P ∧ Q`

| P | Q | P ∧ Q |
|:---:|:---:|:---:|
| V | V | V |
| V | F | F |
| F | V | F |
| F | F | F |

## 7. Se eu tiver dinheiro, então viajarei nas férias.

**Proposições:**

- **P**: Eu tenho dinheiro
- **Q**: Eu viajo nas férias

**Representação lógica:** `P → Q`

| P | Q | P → Q |
|:---:|:---:|:---:|
| V | V | V |
| V | F | F |
| F | V | V |
| F | F | V |

## 8. Eu lerei um livro se e somente se terminar meu trabalho.

**Proposições:**

- **P**: Eu leio um livro
- **Q**: Eu termino meu trabalho

**Representação lógica:** `P ↔ Q`

| P | Q | P ↔ Q |
|:---:|:---:|:---:|
| V | V | V |
| V | F | F |
| F | V | F |
| F | F | V |

## Observações

- O "ou" das frases 2 e 5 foi interpretado como **disjunção inclusiva** (∨): é verdadeiro se ao menos uma das partes for verdadeira, inclusive as duas.
- O condicional **P → Q** só é falso quando P é verdadeiro e Q é falso.
- O bicondicional **P ↔ Q** é verdadeiro quando P e Q têm o mesmo valor lógico.
- Na frase 4, os parênteses importam: "passarei na prova **e** ganharei um presente" forma o consequente, logo `P → (Q ∧ R)` (e não `(P → Q) ∧ R`).
