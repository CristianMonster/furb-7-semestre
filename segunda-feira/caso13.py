from Crypto.Cipher import Blowfish
from helpers import formatar_hex

CHAVE = bytes([65, 66, 67, 68, 69])
NONCE = bytes([0, 20, 10, 120])
texto = "FURB"

# CTR transforma o cipher em stream cipher, então NÃO precisa de padding.
# O nonce tem 4 bytes e os outros 4 bytes viram o contador (total = 8 bytes = bloco do Blowfish).
cipher = Blowfish.new(CHAVE, Blowfish.MODE_CTR, nonce=NONCE)
cifrado = cipher.encrypt(texto.encode())

print(f"Texto simples: {texto} ({len(texto)} bytes)")
print(f"Nonce: {list(NONCE)}")
print(f"\nTexto cifrado (hex):")
print(formatar_hex(cifrado))
print(f"\nTamanho: {len(cifrado)} bytes (igual ao texto simples, sem padding!)")
