from Crypto.Cipher import Blowfish
from Crypto.Util.Padding import pad
from helpers import formatar_hex

CHAVE = bytes([65, 66, 67, 68, 69])
dados = bytes([8, 8, 8, 8, 8, 8, 8, 8])

cipher = Blowfish.new(CHAVE, Blowfish.MODE_ECB)
cifrado = cipher.encrypt(pad(dados, 8, style="pkcs7"))

print(f"Bytes de entrada: {list(dados)}")
print(f"\nTexto cifrado (hex):")
print(formatar_hex(cifrado))
print(f"\nTamanho: {len(cifrado)} bytes")
print("\nCompare os primeiros 8 bytes acima com o ÚLTIMO bloco do caso 3.")
