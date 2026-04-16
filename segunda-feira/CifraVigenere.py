def cifrar(texto, chave):
    texto = texto.upper()
    chave = chave.upper()
    texto_cifrado = ""

    indice_chave = 0  # controla qual letra da chave usar

    for letra in texto:
        if letra == " ":
            texto_cifrado += " "
        else:
            pos_letra = ord(letra) - ord("A")

            letra_chave = chave[indice_chave % len(chave)]
            pos_chave = ord(letra_chave) - ord("A")

            nova_pos = (pos_letra + pos_chave) % 26
            texto_cifrado += chr(nova_pos + ord("A"))

            indice_chave += 1

    return texto_cifrado


def decifrar(texto_cifrado, chave):
    chave = chave.upper()
    texto_decifrado = ""

    indice_chave = 0

    for letra in texto_cifrado:
        if letra == " ":
            texto_decifrado += " "
        else:
            pos_letra = ord(letra) - ord("A")
            letra_chave = chave[indice_chave % len(chave)]
            pos_chave = ord(letra_chave) - ord("A")

            pos_original = (pos_letra - pos_chave + 26) % 26
            texto_decifrado += chr(pos_original + ord("A"))

            indice_chave += 1

    return texto_decifrado


def main():
    print("Cifra de Vigenère\n")

    while True:
        print("1 - Cifrar um texto")
        print("2 - Decifrar um texto")
        print("0 - Sair")
        opcao = input("Escolha: ")

        if opcao == "1":
            texto = input("\nDigite o texto a ser cifrado: ")
            chave = input("Informe a chave: ")
            resultado = cifrar(texto, chave)
            print(f"Texto cifrado: {resultado}\n")

        elif opcao == "2":
            texto = input("\nDigite o texto a ser decifrado: ")
            chave = input("Informe a chave: ")
            resultado = decifrar(texto, chave)
            print(f"Texto decifrado: {resultado}\n")

        elif opcao == "0":
            break

        else:
            print("Opção inválida!\n")


main()
