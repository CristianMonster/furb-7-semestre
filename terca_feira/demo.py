import math
import matplotlib.pyplot as plot

x1 = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
y1 = [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]

x2 = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
y2 = [9.14, 8.14, 8.47, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]

x3 = [8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 19]
y3 = [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 5.56, 7.91, 6.89, 12.50]

x4 = [10.0, 8.0, 13.0, 9.0, 11.0, 14.0, 6.0, 4.0, 12.0, 7.0, 5.0]
y4 = [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]

x5 = [10.0, 8.0, 9.0, 11.0, 14.0, 6.0, 4.0, 12.0, 7.0, 5.0]
y5 = [7.46, 6.77, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]


def media(valores):
    media = 0
    for i in range(len(valores)):
        media = media + valores[i]
    return media / len(valores)


def desvio(valores, media):
    sub = []
    for i in range(len(valores)):
        sub.append(valores[i] - media)
    return sub


def coeficiente_correlacao_numerador(x, y):
    media_x = media(x)
    media_y = media(y)

    sub_x = desvio(x, media_x)
    sub_y = desvio(y, media_y)

    soma_produtos = 0
    for i in range(len(sub_x)):
        mult = sub_x[i] * sub_y[i]
        soma_produtos = soma_produtos + mult
    return soma_produtos


def coeficiente_correlacao_denominador(x, y):
    media_x = media(x)
    media_y = media(y)

    sub_x = desvio(x, media_x)
    sub_y = desvio(y, media_y)

    sub_x2 = []
    for i in range(len(sub_x)):
        sub_x2.append(sub_x[i] ** 2)

    sub_y2 = []
    for i in range(len(sub_y)):
        sub_y2.append(sub_y[i] ** 2)

    soma_sub_x2 = 0
    for i in range(len(sub_x2)):
        soma_sub_x2 = soma_sub_x2 + sub_x2[i]

    soma_sub_y2 = 0
    for i in range(len(sub_y2)):
        soma_sub_y2 = soma_sub_y2 + sub_y2[i]

    mult = math.sqrt(soma_sub_x2 * soma_sub_y2)
    return mult


def correlacao(x, y):
    numerador = coeficiente_correlacao_numerador(x, y)
    denominador = coeficiente_correlacao_denominador(x, y)
    return numerador / denominador


def b1(x, y):
    numerador = coeficiente_correlacao_numerador(x, y)
    media_x = media(x)

    sub_x = []

    for i in range(len(x)):
        sub_x.append(x[i] - media_x)

    sub_x2 = []
    for i in range(len(sub_x)):
        sub_x2.append(sub_x[i] ** 2)

    soma_sub_x2 = 0
    for i in range(len(sub_x2)):
        soma_sub_x2 = soma_sub_x2 + sub_x2[i]

    return numerador / soma_sub_x2


def regressao(x, y):
    coef_b1 = b1(x, y)
    media_x = media(x)
    media_y = media(y)
    coef_b0 = media_y - (coef_b1 * media_x)
    return coef_b0, coef_b1

def reta_regressao(x, y):
    b0, b1 = regressao(x, y)

    x_min = min(x)
    x_max = max(x)
    x_minmax = [x_min, x_max]
    return [b0 + b1 * xi for xi in x_minmax]

def demo(ax, x, y, nome):
    #1 - Gráfico de dispersão
    ax.scatter(x, y, label="dados")

    #2 - Coeficiente de correlação
    r = correlacao(x, y)

    #3 - Linha de regressao
    b0, b1 = regressao(x, y)

    x_min = min(x)
    x_max = max(x)
    x_minmax = [x_min, x_max]
    r_regressao = reta_regressao(x, y)
    ax.plot(x_minmax, r_regressao, color="red", label="reta de regressão")

    #4 - Coeficiente correlacao e regressao no título
    ax.set_title(
        f"Dataset {nome}\n"
        f"r = {r:.5f}, b0 = {b0:.5f}, b1 = {b1:.5f}"
    )

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.legend()

if __name__ == "__main__":
    pares = [
        ("1", x1, y1),
        ("2", x2, y2),
        ("3", x3, y3),
        ("4", x4, y4),
        ("5", x5, y5),
    ]

    fig, axs = plot.subplots(3, 2, figsize=(10, 8))

    demo(axs[0, 0], x1, y1, "1")
    demo(axs[0, 1], x2, y2, "2")
    demo(axs[1, 0], x3, y3, "3")
    demo(axs[1, 1], x4, y4, "4")
    
    demo(axs[2, 1], x5, y5, "Teste")

    plot.tight_layout()
    plot.show()

# 3) Qual dos datasets não é apropriado para regressão linear? Justifique sua resposta.
# R: O Dataset 3, porque não ha variação no valor de X, para uma função de regressão linear não é interessante que o X seja constante

# 4)  Ao analisar o gráfico de dispersão e o resultado da regressão linear para o dataset 4, observa-se um problema. O que deveria ser feito antes de ajustar o modelo de regressão? Justifique sua resposta.
# R: Deveria tratar o outlier, se remover o outlier ele gera um coeficiente de correlacão de valor 1 (r=1), ou seja fica com uma reta "perfeita"
# R: como no exemplo 5, percebe-se que a linha fica "ideal"