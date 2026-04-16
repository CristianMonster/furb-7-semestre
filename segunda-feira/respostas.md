# Respostas — Exercícios Blowfish

**Configuração padrão:** Chave = `[65, 66, 67, 68, 69]` (`"ABCDE"`), Padding = PKCS#5, Tamanho de bloco = 8 bytes (64 bits).

---

## Caso 1 — "FURB" em ECB

**1.1 Conteúdo do texto cifrado:**
```
7F 47 00 AA 6F 5F E0 8B
```

**1.2 Extensão:** **8 bytes** (1 bloco).

**Explicação:** "FURB" tem 4 bytes. O PKCS#5 completa o bloco adicionando 4 bytes de valor `04`, resultando em 8 bytes → 1 bloco cifrado de 8 bytes.

**Comparação Java × Python:**
- Em **Java** usa-se a string `"Blowfish/ECB/PKCS5Padding"` e o padding é aplicado automaticamente pelo `Cipher.doFinal()`.
- Em **Python** (pycryptodome) é necessário aplicar o padding manualmente com `pad(dados, 8, style="pkcs7")` antes de cifrar e `unpad()` depois de decifrar.
- **Conclusão:** o resultado cifrado é **idêntico** nos dois casos. A diferença está apenas no quanto a API abstrai o processo: Java embute o padding no nome do modo, enquanto em Python você chama explicitamente.

---

## Caso 2 — "COMPUTADOR" em ECB

**2.1 Conteúdo:**
```
F3 47 39 AB 76 34 C4 EF
E5 0F F1 B5 54 85 65 72
```

**2.2 Extensão:** **16 bytes** (2 blocos).

**2.3 Por quê?** "COMPUTADOR" tem 10 bytes. Como 10 não é múltiplo de 8, o PKCS#5 completa até 16 bytes, adicionando 6 bytes de valor `06`. Logo, 2 blocos × 8 bytes = 16 bytes cifrados.

---

## Caso 3 — "SABONETE" em ECB

**3.1 Conteúdo (hex):**
```
84 10 91 47 26 04 B9 6A
CD BC 3E 2F EF A7 3B DD
```

**3.2 Extensão:** **16 bytes** (2 blocos).

**3.3 Por quê?** "SABONETE" tem exatamente 8 bytes. **O PKCS#5 é obrigatório sempre**, mesmo quando o texto já tem tamanho múltiplo do bloco. Então ele adiciona um bloco inteiro de padding com 8 bytes de valor `08`, gerando 16 bytes cifrados. Essa regra evita ambiguidade na hora de remover o padding.

---

## Caso 4 — Bytes [8,8,8,8,8,8,8,8] em ECB

**4.1 Conteúdo:**
```
CD BC 3E 2F EF A7 3B DD
CD BC 3E 2F EF A7 3B DD
```

**4.2 Comparação com o último bloco do caso 3:**

Os **primeiros 8 bytes** do caso 4 (`CD BC 3E 2F EF A7 3B DD`) são **exatamente iguais** ao **último bloco** do caso 3 (`CD BC 3E 2F EF A7 3B DD`).

**Por quê?** No caso 3, o bloco de padding adicionado foi `[8,8,8,8,8,8,8,8]` (PKCS#5 para preencher um bloco inteiro). No caso 4, o primeiro bloco do texto simples é exatamente esse mesmo `[8,8,8,8,8,8,8,8]`.

**Conclusão:** No modo ECB, **blocos iguais de texto simples geram blocos iguais de texto cifrado**. Isso é uma fraqueza conhecida do ECB — ele expõe padrões do texto original.

---

## Caso 5 — "SABONETESABONETESABONETE" em ECB

**5.1 Conteúdo:**
```
84 10 91 47 26 04 B9 6A
84 10 91 47 26 04 B9 6A
84 10 91 47 26 04 B9 6A
CD BC 3E 2F EF A7 3B DD
```

**5.2 Extensão:** **32 bytes** (4 blocos).

**5.3 Conclusão:** Os **3 primeiros blocos** do cifrado são **idênticos entre si** (`84 10 91 47 26 04 B9 6A`), porque os 3 "SABONETE" do texto simples são idênticos. O 4º bloco (`CD BC 3E 2F EF A7 3B DD`) é o padding PKCS#5 (`[8,8,8,8,8,8,8,8]` cifrado) — e é igual ao último bloco do caso 3 e aos blocos do caso 4.

Isso confirma a fraqueza do ECB: **padrões repetidos no texto simples aparecem como padrões repetidos no cifrado**. Por isso o ECB não é recomendado para dados reais.

---

## Caso 6 — "FURB" em CBC (IV = [1,1,2,2,3,3,4,4])

**6.1 Conteúdo:**
```
CF 0A 75 A3 54 FB 62 4C
```

Tamanho: 8 bytes. Observe que é totalmente diferente do caso 1 (`7F 47 00 AA 6F 5F E0 8B`), porque o CBC faz XOR do texto simples com o IV antes de cifrar.

---

## Caso 7 — "SABONETESABONETESABONETE" em CBC (IV = [1,1,2,2,3,3,4,4])

**7.1 Conteúdo:**
```
9B 18 13 DA CA F2 D6 50
9D 10 C5 5C 33 F3 6B 09
18 D4 9B F6 CD 0C 12 41
E1 AB 6D 1D 31 19 EA B6
```

**7.2 Comparação com caso 5:**

- No caso 5 (ECB), os 3 primeiros blocos cifrados eram **idênticos**.
- No caso 7 (CBC), os 3 primeiros blocos cifrados são **completamente diferentes entre si**, mesmo com os mesmos 8 bytes "SABONETE" em cada um.

**Conclusão:** O CBC resolve a fraqueza do ECB. Cada bloco é XOR-zado com o cifrado do bloco anterior antes de ser cifrado, então blocos idênticos no texto simples produzem cifrados diferentes. **O CBC esconde padrões.**

---

## Caso 8 — "SABONETESABONETESABONETE" em CBC (IV = [10,20,30,40,50,60,70,80])

**8.1 Conteúdo:**
```
10 98 1F E3 00 9F 1F E0
AB 75 92 17 9C 36 1C C7
AF 8E B3 90 B7 9E BC 8E
D6 A1 F7 1D 43 E1 C0 C4
```

**8.2 Comparação com caso 7:** O texto cifrado é **completamente diferente** do caso 7. Mudar apenas o IV já gera um cifrado totalmente distinto — mesmo com a mesma chave e mesmo texto simples.

**Conclusão:** O IV é essencial no CBC. Um IV diferente produz um cifrado diferente, protegendo contra ataques que comparam múltiplas mensagens cifradas com a mesma chave.

**8.3 Decifrando o cifrado do caso 8 com o IV [1,1,2,2,3,3,4,4]:**

Resultado decifrado (bytes em hex):
```
58 54 5E 65 7F 7A 16 11   ← primeiro bloco corrompido (lixo)
53 41 42 4F 4E 45 54 45   ← "SABONETE"
53 41 42 4F 4E 45 54 45   ← "SABONETE"
08 08 08 08 08 08 08 08   ← padding PKCS#5 intacto
```

Texto final: `XT^ezSABONETESABONETE` (o `XT^ez...` é o lixo do primeiro bloco).

**Conclusão:** Apenas o **primeiro bloco** ficou corrompido, os demais decifraram perfeitamente. No CBC, só o primeiro bloco depende do IV — a partir do segundo, cada bloco é decifrado usando o **bloco cifrado anterior** (que é igual, pois não depende do IV). Por isso o erro de IV é **localizado**, não se propaga.

---

## Caso 9 — "FURB" em ECB, decifrado com chave errada "11111"

**Cifrado (com chave correta "ABCDE"):** `7F 47 00 AA 6F 5F E0 8B`

**Decifrando com a chave "11111":**
- Bytes decifrados brutos: `9D 64 F3 A9 FE F0 38 47`
- Erro lançado pela biblioteca: **`Padding is incorrect.`**

**Explicação:** Com a chave errada, o Blowfish produz 8 bytes aparentemente aleatórios. Esses bytes dificilmente formam um padding PKCS#5 válido (últimos bytes iguais, com valor entre 1 e 8). A biblioteca detecta isso e lança exceção. **Sem a chave correta, é impossível recuperar o texto original.**

---

## Caso 10 — Cifragem de arquivo PDF

**10.1 Tamanhos:**

- Original (`exercicio.pdf`): `N` bytes
- Cifrado (`saida.bin`): `N + (8 - N % 8)` bytes (entre 1 e 8 bytes a mais, por causa do padding PKCS#5)

Execute `caso10.py` com o PDF no diretório para ver os valores exatos.

---

## Caso 11 — Decifragem do arquivo PDF

O arquivo `descriptografado.pdf` deve abrir **normalmente**, com o mesmo conteúdo do PDF original. Isso mostra que a cifragem é reversível quando se tem a chave correta.

---

## Caso 12 — "FURB" em PCBC

**12.1 Conteúdo:**
```
CF 0A 75 A3 54 FB 62 4C
```

**Observação:** Para um texto de um único bloco (como "FURB"), o resultado do PCBC é **idêntico** ao CBC (caso 6). A diferença entre PCBC e CBC só aparece **a partir do segundo bloco**, porque o PCBC propaga o XOR do texto simples anterior + cifrado anterior, enquanto o CBC só propaga o cifrado anterior.

O pycryptodome não tem PCBC nativo; foi implementado manualmente no [caso12.py](caso12.py) usando ECB como primitiva.

---

## Caso 13 — "FURB" em CTR (nonce = [0,20,10,120])

**13.1 Texto cifrado:** `F0 0A C8 EB`

**Tamanho:** **4 bytes** (igual ao texto simples!).

**Por quê?** O modo CTR transforma a cifra de bloco em **cifra de fluxo (stream cipher)**. Ele cifra um contador e faz XOR do resultado com o texto simples, byte a byte. Como não precisa preencher blocos, **não há padding**, e o cifrado tem exatamente o mesmo tamanho do texto original.
