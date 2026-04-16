from Crypto.Cipher import Blowfish
from Crypto.Util.Padding import pad
from helpers import formatar_hex

CHAVE = bytes([65, 66, 67, 68, 69])
IV = bytes([1, 1, 2, 2, 3, 3, 4, 4])
texto = "SABONETESABONETESABONETE"

cipher = Blowfish.new(CHAVE, Blowfish.MODE_CBC, iv=IV)
cifrado = cipher.encrypt(pad(texto.encode(), 8, style="pkcs7"))

print(f"Texto simples: {texto}")
print(f"IV: {list(IV)}")
print(f"\nTexto cifrado (hex):")
print(formatar_hex(cifrado))
print(f"\nTamanho: {len(cifrado)} bytes")
print("\nRepare: apesar dos blocos do texto serem iguais, no CBC os blocos cifrados são DIFERENTES.")
