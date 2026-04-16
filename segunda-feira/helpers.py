def formatar_hex(dados):
    resultado = ""
    for i in range(len(dados)):
        resultado += f"{dados[i]:02X}"
        if (i + 1) % 8 == 0:
            resultado += "\n"
        else:
            resultado += " "
    return resultado.strip()
