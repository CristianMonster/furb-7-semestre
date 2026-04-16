from Crypto.Cipher import Blowfish
from Crypto.Util.Padding import pad, unpad

# Configuração padrão usada em todos os exercícios
CHAVE = bytes([65, 66, 67, 68, 69])  # b"ABCDE"
TAMANHO_BLOCO = 8  # Blowfish = bloco de 64 bits


# ------------------ Helpers ------------------

def formatar_hex(dados):
    """Formata bytes em hex maiúsculo, 8 bytes por linha."""
    resultado = ""
    for i in range(len(dados)):
        resultado += f"{dados[i]:02X}"
        if (i + 1) % 8 == 0:
            resultado += "\n"
        else:
            resultado += " "
    return resultado.strip()


def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


def pcbc_cifrar(texto_bytes, chave, iv):
    """PCBC manual: pycryptodome não suporta esse modo nativamente.
    Fórmula: C_i = E(P_i XOR P_{i-1} XOR C_{i-1}), com IV no primeiro bloco."""
    cipher = Blowfish.new(chave, Blowfish.MODE_ECB)
    padded = pad(texto_bytes, TAMANHO_BLOCO, style="pkcs7")
    cifrado = b""
    anterior = iv
    for i in range(0, len(padded), TAMANHO_BLOCO):
        bloco = padded[i : i + TAMANHO_BLOCO]
        entrada = xor_bytes(bloco, anterior)
        bloco_cifrado = cipher.encrypt(entrada)
        cifrado += bloco_cifrado
        anterior = xor_bytes(bloco, bloco_cifrado)
    return cifrado


def cifrar_ecb(texto_bytes):
    cipher = Blowfish.new(CHAVE, Blowfish.MODE_ECB)
    return cipher.encrypt(pad(texto_bytes, TAMANHO_BLOCO, style="pkcs7"))


def cifrar_cbc(texto_bytes, iv):
    cipher = Blowfish.new(CHAVE, Blowfish.MODE_CBC, iv=iv)
    return cipher.encrypt(pad(texto_bytes, TAMANHO_BLOCO, style="pkcs7"))


def imprimir_titulo(titulo):
    print("\n" + "=" * 50)
    print(titulo)
    print("=" * 50)


# ------------------ Casos ------------------

def caso1():
    imprimir_titulo("CASO 1 — 'FURB' em ECB")
    cifrado = cifrar_ecb(b"FURB")
    print("Texto cifrado (hex):")
    print(formatar_hex(cifrado))
    print(f"Tamanho: {len(cifrado)} bytes")


def caso2():
    imprimir_titulo("CASO 2 — 'COMPUTADOR' em ECB")
    cifrado = cifrar_ecb(b"COMPUTADOR")
    print("Texto cifrado (hex):")
    print(formatar_hex(cifrado))
    print(f"Tamanho: {len(cifrado)} bytes")


def caso3():
    imprimir_titulo("CASO 3 — 'SABONETE' em ECB")
    cifrado = cifrar_ecb(b"SABONETE")
    print("Texto cifrado (hex):")
    print(formatar_hex(cifrado))
    print(f"Tamanho: {len(cifrado)} bytes")


def caso4():
    imprimir_titulo("CASO 4 — bytes [8,8,8,8,8,8,8,8] em ECB")
    dados = bytes([8, 8, 8, 8, 8, 8, 8, 8])
    cifrado = cifrar_ecb(dados)
    print("Texto cifrado (hex):")
    print(formatar_hex(cifrado))
    print(f"Tamanho: {len(cifrado)} bytes")
    print("Compare os primeiros 8 bytes com o ULTIMO bloco do caso 3.")


def caso5():
    imprimir_titulo("CASO 5 — 'SABONETESABONETESABONETE' em ECB")
    cifrado = cifrar_ecb(b"SABONETESABONETESABONETE")
    print("Texto cifrado (hex):")
    print(formatar_hex(cifrado))
    print(f"Tamanho: {len(cifrado)} bytes")
    print("Repare: os 3 primeiros blocos sao IDENTICOS (fraqueza do ECB).")


def caso6():
    imprimir_titulo("CASO 6 — 'FURB' em CBC, IV=[1,1,2,2,3,3,4,4]")
    iv = bytes([1, 1, 2, 2, 3, 3, 4, 4])
    cifrado = cifrar_cbc(b"FURB", iv)
    print("Texto cifrado (hex):")
    print(formatar_hex(cifrado))
    print(f"Tamanho: {len(cifrado)} bytes")


def caso7():
    imprimir_titulo("CASO 7 — 'SABONETESABONETESABONETE' em CBC, IV=[1,1,2,2,3,3,4,4]")
    iv = bytes([1, 1, 2, 2, 3, 3, 4, 4])
    cifrado = cifrar_cbc(b"SABONETESABONETESABONETE", iv)
    print("Texto cifrado (hex):")
    print(formatar_hex(cifrado))
    print(f"Tamanho: {len(cifrado)} bytes")
    print("No CBC, blocos iguais geram cifrados DIFERENTES (ao contrario do ECB).")


def caso8():
    imprimir_titulo("CASO 8 — 'SABONETESABONETESABONETE' em CBC, IV=[10,20,30,40,50,60,70,80]")
    iv_novo = bytes([10, 20, 30, 40, 50, 60, 70, 80])
    iv_errado = bytes([1, 1, 2, 2, 3, 3, 4, 4])
    cifrado = cifrar_cbc(b"SABONETESABONETESABONETE", iv_novo)
    print("Texto cifrado (hex):")
    print(formatar_hex(cifrado))
    print(f"Tamanho: {len(cifrado)} bytes")

    print("\n--- 8.3: Decifrando com IV ERRADO [1,1,2,2,3,3,4,4] ---")
    decipher = Blowfish.new(CHAVE, Blowfish.MODE_CBC, iv=iv_errado)
    decifrado_bruto = decipher.decrypt(cifrado)
    print("Bytes decifrados (hex):")
    print(formatar_hex(decifrado_bruto))
    try:
        decifrado = unpad(decifrado_bruto, TAMANHO_BLOCO, style="pkcs7").decode("utf-8", errors="replace")
        print(f"Texto: {decifrado}")
        print("Apenas o PRIMEIRO bloco ficou corrompido. Os demais decifraram certo.")
    except Exception as e:
        print(f"Erro: {e}")


def caso9():
    imprimir_titulo("CASO 9 — 'FURB' em ECB, decifrado com chave errada '11111'")
    cifrado = cifrar_ecb(b"FURB")
    print(f"Cifrado (chave correta 'ABCDE'): {formatar_hex(cifrado)}")

    chave_errada = b"11111"
    decipher = Blowfish.new(chave_errada, Blowfish.MODE_ECB)
    decifrado_bruto = decipher.decrypt(cifrado)
    print(f"Bytes decifrados (hex): {formatar_hex(decifrado_bruto)}")
    try:
        decifrado = unpad(decifrado_bruto, TAMANHO_BLOCO, style="pkcs7").decode("utf-8", errors="replace")
        print(f"Texto: {decifrado}")
    except Exception as e:
        print(f"Erro no padding: {e}")
        print("O lixo gerado nao tem padding PKCS#5 valido.")


def caso10_e_11():
    imprimir_titulo("CASO 10 e 11 — Cifra e decifra arquivo PDF")
    arquivo_pdf = "exercicio.pdf"
    arquivo_cifrado = "saida.bin"
    arquivo_decifrado = "descriptografado.pdf"

    try:
        with open(arquivo_pdf, "rb") as f:
            dados = f.read()
    except FileNotFoundError:
        print(f"Arquivo '{arquivo_pdf}' nao encontrado. Pule os casos 10/11 ou coloque o PDF no diretorio.")
        return

    # Caso 10: cifra
    cifrado = cifrar_ecb(dados)
    with open(arquivo_cifrado, "wb") as f:
        f.write(cifrado)
    print(f"Original: {len(dados)} bytes")
    print(f"Cifrado:  {len(cifrado)} bytes (diferenca = padding PKCS#5)")

    # Caso 11: decifra
    cipher = Blowfish.new(CHAVE, Blowfish.MODE_ECB)
    decifrado = unpad(cipher.decrypt(cifrado), TAMANHO_BLOCO, style="pkcs7")
    with open(arquivo_decifrado, "wb") as f:
        f.write(decifrado)
    print(f"Decifrado salvo em '{arquivo_decifrado}' ({len(decifrado)} bytes)")


def caso12():
    imprimir_titulo("CASO 12 — 'FURB' em PCBC, IV=[1,1,2,2,3,3,4,4]")
    # PCBC nao existe no pycryptodome, foi implementado manualmente (ver pcbc_cifrar)
    iv = bytes([1, 1, 2, 2, 3, 3, 4, 4])
    cifrado = pcbc_cifrar(b"FURB", CHAVE, iv)
    print("Texto cifrado (hex):")
    print(formatar_hex(cifrado))
    print(f"Tamanho: {len(cifrado)} bytes")


def caso13():
    imprimir_titulo("CASO 13 — 'FURB' em CTR, nonce=[0,20,10,120]")
    nonce = bytes([0, 20, 10, 120])
    cipher = Blowfish.new(CHAVE, Blowfish.MODE_CTR, nonce=nonce)
    cifrado = cipher.encrypt(b"FURB")
    print("Texto cifrado (hex):")
    print(formatar_hex(cifrado))
    print(f"Tamanho: {len(cifrado)} bytes (sem padding — CTR e stream cipher)")


def main():
    print(f"Chave usada em todos os casos: {list(CHAVE)} (\"ABCDE\")")
    caso1()
    caso2()
    caso3()
    caso4()
    caso5()
    caso6()
    caso7()
    caso8()
    caso9()
    caso10_e_11()
    caso12()
    caso13()


main()
