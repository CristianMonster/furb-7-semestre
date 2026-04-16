from Crypto.Cipher import Blowfish
from Crypto.Util.Padding import pad
from helpers import formatar_hex

CHAVE = bytes([65, 66, 67, 68, 69])
texto = "SABONETESABONETESABONETE"

cipher = Blowfish.new(CHAVE, Blowfish.MODE_ECB)
cifrado = cipher.encrypt(pad(texto.encode(), 8, style="pkcs7"))

print(f"Texto simples: {texto} ({len(texto)} bytes)")
print(f"\nTexto cifrado (hex):")
print(formatar_hex(cifrado))
print(f"\nTamanho: {len(cifrado)} bytes")
print("\nRepare que os 3 primeiros blocos de 8 bytes são IDÊNTICOS.")
