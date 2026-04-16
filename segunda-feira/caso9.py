from Crypto.Cipher import Blowfish
from Crypto.Util.Padding import pad, unpad
from helpers import formatar_hex

CHAVE_CORRETA = bytes([65, 66, 67, 68, 69])  # "ABCDE"
CHAVE_ERRADA = b"11111"

texto = "FURB"

# Cifra com chave correta
cipher = Blowfish.new(CHAVE_CORRETA, Blowfish.MODE_ECB)
cifrado = cipher.encrypt(pad(texto.encode(), 8, style="pkcs7"))

print(f"Texto simples: {texto}")
print(f"Chave correta: {CHAVE_CORRETA}")
print(f"\nTexto cifrado (hex):")
print(formatar_hex(cifrado))

# Tenta decifrar com chave errada
print(f"\n--- Tentando decifrar com chave ERRADA: {CHAVE_ERRADA} ---")
decipher = Blowfish.new(CHAVE_ERRADA, Blowfish.MODE_ECB)
decifrado_bruto = decipher.decrypt(cifrado)

print(f"\nBytes decifrados (hex):")
print(formatar_hex(decifrado_bruto))

try:
    decifrado = unpad(decifrado_bruto, 8, style="pkcs7").decode("utf-8", errors="replace")
    print(f"\nTexto decifrado: {decifrado}")
except Exception as e:
    print(f"\nErro ao remover padding: {e}")
    print("O lixo gerado não tem um padding PKCS#5 válido, então a biblioteca reclama.")
