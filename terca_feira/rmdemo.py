import numpy as np
import pandas as pd
import math
import matplotlib.pyplot as plot
from mpl_toolkits.mplot3d import Axes3D 

data = pd.read_csv("/Users/cristianmonster/Documents/furb/terca_feira/content/data.csv", header=None)
db = data.describe()

#A primeira coluna é o tamanho da casa, a segunda coluna é o número de quartos, e a terceira coluna é o preço da casa.
#print(db)
#Qual a média de preço das casas? Quanto custa a menor casa? Quantos quartos tem a casa mais cara?

#media do preço das casas
#print(db.loc["mean", 2])

#menor casa
#print(db.loc["min", 0])

#casa cara é o valor da casa mais cara
#casaCara = db.loc["max", 2]
# número de quartos da casa mais cara
#print(data.loc[data[2] == casaCara, 1].iloc[0])
# c) X: variáveis independentes (tamanho da casa, nº de quartos); y: preço
X = data.iloc[:, [0, 1]].to_numpy(dtype=float)
y = data.iloc[:, 2].to_numpy(dtype=float)

#print("X (formato n×2):\n", X)
#print("y (vetor de preços):\n", y)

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

def plota_dataset(ax, x, y, nome):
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


# --- main anterior (mantido comentado; o novo main abaixo é o acréscimo) ---
# if __name__ == "__main__":
#     x1 = []
#     print(data[0])
#     x1 = data.iloc[:, 0].to_numpy(dtype=int)
#     x2 = data.iloc[:, 1].to_numpy(dtype=int)
#
#     pares = [
#         ("1", x1, y),
#         ("2", x2, y),
#     ]
#
#     fig, axs = plot.subplots(2, 2, figsize=(10, 8))
#
#     plota_dataset(axs[0, 0], x1, y, "1")
#     plota_dataset(axs[0, 1], x2, y, "2")
#
#     plot.tight_layout()
#     plot.show()


def regressao_multipla_equacao_normal(xs, y):
    n = len(y)
    X_mat = np.column_stack([np.ones(n), xs])
    Xt = np.transpose(X_mat)
    XtX = Xt @ X_mat
    inv_XtX = np.linalg.inv(XtX)
    Xty = Xt @ y
    beta = inv_XtX @ Xty
    return beta


def plota_dispersao_3d_regressao(tamanho, quartos, preco, beta):
    fig = plot.figure(figsize=(10, 7))
    ax = fig.add_subplot(111, projection="3d")
    ax.scatter(tamanho, quartos, preco, c="steelblue", alpha=0.75, label="Casas")

    s = np.linspace(tamanho.min(), tamanho.max(), 25)
    q = np.linspace(quartos.min(), quartos.max(), 25)
    S, Q = np.meshgrid(s, q)
    Z = beta[0] + beta[1] * S + beta[2] * Q
    ax.plot_surface(S, Q, Z, color="coral", alpha=0.35, linewidth=0, antialiased=True)

    ax.set_xlabel("Tamanho da casa")
    ax.set_ylabel("Número de quartos")
    ax.set_zlabel("Preço")
    ax.set_title(
        "Regressão múltipla (β = (XᵗX)⁻¹Xᵗy)\n"
        f"β₀={beta[0]:.0f}, β₁={beta[1]:.2f}, β₂={beta[2]:.0f}"
    )
    ax.legend(loc="upper left")
    plot.tight_layout()

if __name__ == "__main__":
    # Mesmo fluxo do main anterior + regressão múltipla e gráfico 3D
    print(data[0])
    x1 = data.iloc[:, 0].to_numpy(dtype=float)
    x2 = data.iloc[:, 1].to_numpy(dtype=float)

    pares = [
        ("1", x1, y),
        ("2", x2, y),
    ]

    fig, axs = plot.subplots(2, 2, figsize=(10, 8))

    plota_dataset(axs[0, 0], x1, y, "1")
    plota_dataset(axs[0, 1], x2, y, "2")

    #plot.tight_layout()
    #plot.show()

    beta = regressao_multipla_equacao_normal(X, y)
    print("β = (X^t X)^(-1) X^t y  →  beta =", beta)
    plota_dispersao_3d_regressao(x1, x2, y, beta)
    plot.show()
