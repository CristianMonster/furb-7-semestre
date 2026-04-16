from Crypto.Cipher import Blowfish
from Crypto.Util.Padding import unpad

CHAVE = bytes([65, 66, 67, 68, 69])
ARQUIVO_ENTRADA = "saida.bin"
ARQUIVO_SAIDA = "descriptografado.pdf"

# Lê o arquivo cifrado
with open(ARQUIVO_ENTRADA, "rb") as f:
    cifrado = f.read()

# Decifra
cipher = Blowfish.new(CHAVE, Blowfish.MODE_ECB)
decifrado = unpad(cipher.decrypt(cifrado), 8, style="pkcs7")

# Salva o PDF recuperado
with open(ARQUIVO_SAIDA, "wb") as f:
    f.write(decifrado)

print(f"Arquivo cifrado lido: {ARQUIVO_ENTRADA} ({len(cifrado)} bytes)")
print(f"Arquivo decifrado salvo: {ARQUIVO_SAIDA} ({len(decifrado)} bytes)")
print("Tente abrir o PDF para ver se voltou certo.")
