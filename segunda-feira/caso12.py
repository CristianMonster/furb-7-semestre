from Crypto.Cipher import Blowfish
from Crypto.Util.Padding import pad
from helpers import formatar_hex

# PCBC não é suportado diretamente pelo pycryptodome, então implementamos manualmente
# usando o Blowfish em modo ECB como primitiva.
#
# Fórmula do PCBC:
#   C_i = E(P_i XOR P_{i-1} XOR C_{i-1})
#   Para o primeiro bloco: P_{-1} XOR C_{-1} = IV

CHAVE = bytes([65, 66, 67, 68, 69])
IV = bytes([1, 1, 2, 2, 3, 3, 4, 4])
texto = "FURB"


def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


def pcbc_cifrar(texto_bytes, chave, iv):
    cipher = Blowfish.new(chave, Blowfish.MODE_ECB)
    padded = pad(texto_bytes, 8, style="pkcs7")

    cifrado = b""
    anterior = iv  # guarda P_{i-1} XOR C_{i-1}, começa como IV

    for i in range(0, len(padded), 8):
        bloco = padded[i : i + 8]
        entrada = xor_bytes(bloco, anterior)
        bloco_cifrado = cipher.encrypt(entrada)
        cifrado += bloco_cifrado
        anterior = xor_bytes(bloco, bloco_cifrado)

    return cifrado


cifrado = pcbc_cifrar(texto.encode(), CHAVE, IV)

print(f"Texto simples: {texto}")
print(f"IV: {list(IV)}")
print(f"\nTexto cifrado (hex):")
print(formatar_hex(cifrado))
print(f"\nTamanho: {len(cifrado)} bytes")
