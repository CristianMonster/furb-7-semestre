from Crypto.Cipher import Blowfish
from Crypto.Util.Padding import pad

CHAVE = bytes([65, 66, 67, 68, 69])
ARQUIVO_ENTRADA = "exercicio.pdf"  # ajuste se o PDF tiver outro nome
ARQUIVO_SAIDA = "saida.bin"

# Lê o arquivo original
with open(ARQUIVO_ENTRADA, "rb") as f:
    dados = f.read()

# Cifra todo o conteúdo
cipher = Blowfish.new(CHAVE, Blowfish.MODE_ECB)
cifrado = cipher.encrypt(pad(dados, 8, style="pkcs7"))

# Salva o arquivo cifrado
with open(ARQUIVO_SAIDA, "wb") as f:
    f.write(cifrado)

print(f"Arquivo original: {ARQUIVO_ENTRADA} ({len(dados)} bytes)")
print(f"Arquivo cifrado: {ARQUIVO_SAIDA} ({len(cifrado)} bytes)")
print(f"Diferença: {len(cifrado) - len(dados)} bytes (padding PKCS#5)")
