def cifrar(texto, num_trilhos):
    texto = texto.replace(" ", "").upper()

    # uma string vazia pra cada trilho
    trilhos = [""] * num_trilhos

    trilho_atual = 0
    descendo = True 

    for letra in texto:
        trilhos[trilho_atual] += letra

        if trilho_atual == num_trilhos - 1:
            descendo = False
        elif trilho_atual == 0:
            descendo = True

        if descendo:
            trilho_atual += 1
        else:
            trilho_atual -= 1

    # junta todos os trilhos para formar o texto cifrado
    texto_cifrado = "".join(trilhos)
    return texto_cifrado


def decifrar(texto_cifrado, num_trilhos):
    tamanho = len(texto_cifrado)

    indices_trilhos = [[] for _ in range(num_trilhos)] #cria multiplas listas independentes para cada trilho

    trilho_atual = 0
    descendo = True

    for i in range(tamanho):
        indices_trilhos[trilho_atual].append(i)

        if trilho_atual == num_trilhos - 1:
            descendo = False
        elif trilho_atual == 0:
            descendo = True

        if descendo:
            trilho_atual += 1
        else:
            trilho_atual -= 1

    letras_por_trilho = []
    idx = 0
    for trilho in indices_trilhos:
        letras = texto_cifrado[idx : idx + len(trilho)]
        letras_por_trilho.append(list(letras))
        idx += len(trilho)

    # reconstroi o texto original
    texto_decifrado = [""] * tamanho
    for trilho, indices in enumerate(indices_trilhos):
        for pos, i in enumerate(indices):
            texto_decifrado[i] = letras_por_trilho[trilho][pos]

    return "".join(texto_decifrado)


def main():
    print("Cifra de Cerca Ferroviária\n")

    while True:
        print("O que você quer fazer?")
        print("1 - Cifrar um texto")
        print("2 - Decifrar um texto")
        print("0 - Sair")
        opcao = input("Escolha: ")

        if opcao == "1":
            texto = input("\nDigite o texto a ser cifrado: ")
            num_trilhos = int(input("Informe o número de trilhos: "))
            resultado = cifrar(texto, num_trilhos)
            print(f"Texto cifrado: {resultado}\n")

        elif opcao == "2":
            texto = input("\nDigite o texto a ser decifrado: ")
            num_trilhos = int(input("Informe o número de trilhos usado na cifragem: "))
            resultado = decifrar(texto, num_trilhos)
            print(f"Texto decifrado: {resultado}\n")

        elif opcao == "0":
            print("Saindo...")
            break

        else:
            print("Opção inválida!\n")


main()
