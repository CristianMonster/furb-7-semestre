import math

def cifrar(texto, num_colunas):
    texto = texto.replace(" ", "").upper()

    num_linhas = math.ceil(len(texto) / num_colunas)

    # preenche com x se o texto for menor que a matriz pra nao dar erro de indice
    total_celulas = num_linhas * num_colunas
    texto_preenchido = texto + "X" * (total_celulas - len(texto))

    # Monta a matriz e le ela para formatar
    matriz = []
    inicio = 0
    for _ in range(num_linhas):
        fim = inicio + num_colunas
        linha = texto_preenchido[inicio : fim]
        matriz.append(linha)
        inicio = fim

    texto_cifrado = ""
    for col in range(num_colunas):
        for linha in matriz:
            texto_cifrado += linha[col]

    return texto_cifrado


def decifrar(texto_cifrado, num_colunas):
    tamanho = len(texto_cifrado)
    num_linhas = math.ceil(tamanho / num_colunas)

    matriz = [[""] * num_colunas for _ in range(num_linhas)]

    idx = 0
    for col in range(num_colunas):
        for linha in range(num_linhas):
            matriz[linha][col] = texto_cifrado[idx]
            idx += 1

    texto_decifrado = ""
    for linha in matriz:
        texto_decifrado += "".join(linha)

    # remove os x de preenchimento
    texto_decifrado = texto_decifrado.rstrip("X")

    return texto_decifrado


def main():
    print("Cifra de transposição geométrica colunar\n")

    while True:
        print("O que você quer fazer?")
        print("1 - Cifrar um texto")
        print("2 - Decifrar um texto")
        print("0 - Sair")
        opcao = input("Escolha: ")

        if opcao == "1":
            texto = input("\nDigite o texto a ser cifrado: ")
            num_colunas = int(input("Informe o número de colunas: "))
            result = cifrar(texto, num_colunas)
            print(f"Texto cifrado: {result}\n")

        elif opcao == "2":
            texto = input("\nDigite o texto a ser decifrado: ")
            num_colunas = int(input("Informe o número de colunas usado na cifragem: "))
            resultado = decifrar(texto, num_colunas)
            print(f"Texto decifrado: {resultado}\n")

        elif opcao == "0":
            print("Programa encerrado")
            break

        else:
            print("Opção inválida!\n")


main()
