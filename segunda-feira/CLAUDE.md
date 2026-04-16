# Segunda-Feira — Criptografia de Chave Simétrica (FURB)

## Sobre o projeto

Exercícios práticos de criptografia simétrica implementados em Python, nível estudante.

## Arquivos

| Arquivo | Descrição |
|---|---|
| `questao1.py` | Cifra de Transposição Geométrica Colunar |
| `questao2.py` | Cifra de Cerca Ferroviária (Rail Fence) |
| `CifraVigenere.py` | Cifra de Vigenère |

## Convenções adotadas

- Texto sempre convertido para maiúsculo antes de cifrar
- Espaços removidos nas cifras de transposição (questao1 e questao2)
- Espaços mantidos (não cifrados) na Cifra de Vigenère
- Padding com `X` para completar a matriz na transposição colunar
- Cada arquivo tem menu interativo com opções cifrar / decifrar / sair

## Como executar

```bash
python3 questao1.py
python3 questao2.py
python3 CifraVigenere.py
```
