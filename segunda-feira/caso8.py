from Crypto.Cipher import Blowfish
from Crypto.Util.Padding import pad, unpad
from helpers import formatar_hex

CHAVE = bytes([65, 66, 67, 68, 69])
IV_CIFRAGEM = bytes([10, 20, 30, 40, 50, 60, 70, 80])
IV_ERRADO = bytes([1, 1, 2, 2, 3, 3, 4, 4])
texto = "SABONETESABONETESABONETE"

# Cifra com IV novo
cipher = Blowfish.new(CHAVE, Blowfish.MODE_CBC, iv=IV_CIFRAGEM)
cifrado = cipher.encrypt(pad(texto.encode(), 8, style="pkcs7"))

print(f"Texto simples: {texto}")
print(f"IV cifragem: {list(IV_CIFRAGEM)}")
print(f"\nTexto cifrado (hex):")
print(formatar_hex(cifrado))
print(f"\nTamanho: {len(cifrado)} bytes")

# Tenta decifrar com IV errado
print(f"\n--- Decifrando com IV ERRADO: {list(IV_ERRADO)} ---")
decipher = Blowfish.new(CHAVE, Blowfish.MODE_CBC, iv=IV_ERRADO)
decifrado_bruto = decipher.decrypt(cifrado)

# Mostra em hex para ver o que aconteceu com o primeiro bloco
print(f"\nBytes decifrados (hex):")
print(formatar_hex(decifrado_bruto))

# Tenta remover o padding e mostrar como texto
try:
    decifrado = unpad(decifrado_bruto, 8, style="pkcs7").decode("utf-8", errors="replace")
    print(f"\nTexto decifrado: {decifrado}")
    print("\nRepare: apenas o PRIMEIRO bloco ficou corrompido. Os outros decifraram certo!")
except Exception as e:
    print(f"\nErro no padding: {e}")
