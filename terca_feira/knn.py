import numpy as np
import scipy.io as scipy
import matplotlib.pyplot as plt


def distanciaEuclidiana(p, q):
    # d(p, q) = sqrt( sum( (p_i - q_i)^2 ) )
    soma = 0
    for i in range(len(p)):
        soma += (p[i] - q[i]) ** 2
    return soma ** 0.5


def ordenar(distancias):
    # Bubble sort mantendo o índice original de cada distância
    dist = list(distancias)
    ind  = list(range(len(dist)))
    n = len(dist)
    for i in range(n):
        for j in range(0, n - i - 1):
            if dist[j] > dist[j + 1]:
                dist[j], dist[j + 1] = dist[j + 1], dist[j]
                ind[j],  ind[j + 1]  = ind[j + 1],  ind[j]
    return dist, ind


def moda(rotulos):
    contagem = {}
    for r in rotulos:
        contagem[r] = contagem.get(r, 0) + 1
    return max(contagem, key=contagem.get)


def meuKnn(dadosTrain, rotuloTrain, dadosTeste, k):
    rotulosTreino = rotuloTrain.flatten().tolist()
    previstos = []

    for exemplo in dadosTeste:
        # Calcula d(exemplo, treino_i) para cada exemplo de treino
        distancias = []
        for treino in dadosTrain:
            distancias.append(distanciaEuclidiana(treino, exemplo))

        # Ordena as distâncias e mantém os índices originais
        distOrdenada, ind = ordenar(distancias)

        # Pega os rótulos dos k vizinhos mais próximos
        k_rotulos = [rotulosTreino[ind[i]] for i in range(k)]

        # Rótulo previsto = moda dos k rótulos
        rotulo_previsto = moda(k_rotulos)
        previstos.append(rotulo_previsto)

    return np.array(previstos)


def getDadosRotulo(dados, rotulos, rotulo, indice):
    rotulos_flat = rotulos.flatten()
    ret = []
    for idx in range(len(dados)):
        if rotulos_flat[idx] == rotulo:
            ret.append(dados[idx][indice])
    return ret


def visualizaPontos(dados, rotulos, d1, d2):
    fig, ax = plt.subplots()
    ax.scatter(getDadosRotulo(dados, rotulos, 1, d1), getDadosRotulo(dados, rotulos, 1, d2), c='red',   marker='^', label='Classe 1')
    ax.scatter(getDadosRotulo(dados, rotulos, 2, d1), getDadosRotulo(dados, rotulos, 2, d2), c='blue',  marker='+', label='Classe 2')
    ax.scatter(getDadosRotulo(dados, rotulos, 3, d1), getDadosRotulo(dados, rotulos, 3, d2), c='green', marker='.', label='Classe 3')
    ax.legend()
    ax.set_xlabel(f'Dimensão {d1}')
    ax.set_ylabel(f'Dimensão {d2}')
    plt.title(f'Visualização - dimensões {d1} e {d2}')
    plt.show()


# =============================================================================
# Grupo de Dados 1 - grupoDados1.mat (Iris)
# =============================================================================
print("=" * 60)
print("GRUPO DE DADOS 1 - grupoDados1.mat")
print("=" * 60)

mat = scipy.loadmat('grupoDados1.mat')
grupoTest  = mat['grupoTest']
grupoTrain = mat['grupoTrain']
testRots   = mat['testRots']
trainRots  = mat['trainRots']

# 1-NN (k=1) — esperado: ~96%
rotuloPrevisto = meuKnn(grupoTrain, trainRots, grupoTest, 1)
estaCorreto = rotuloPrevisto == testRots.flatten()
acuracia_1nn = estaCorreto.sum() / len(testRots.flatten())
print(f"Acurácia 1-NN  (k=1):  {acuracia_1nn * 100:.1f}%")

# k-NN (k=10) — esperado: ~94%
rotuloPrevisto_k10 = meuKnn(grupoTrain, trainRots, grupoTest, 10)
estaCorreto_k10 = rotuloPrevisto_k10 == testRots.flatten()
acuracia_k10 = estaCorreto_k10.sum() / len(testRots.flatten())
print(f"Acurácia k-NN  (k=10): {acuracia_k10 * 100:.1f}%")

# Visualização dos dados de treino (dimensões 0 e 1, i.e. d1=0, d2=1)
visualizaPontos(grupoTrain, trainRots, 0, 1)

# =============================================================================
# Q1.1 — Acurácia máxima variando k
# =============================================================================
print("\nQ1.1 — Testando diferentes valores de k:")
melhor_k, melhor_acc = 1, 0
for k in range(1, 21):
    prev = meuKnn(grupoTrain, trainRots, grupoTest, k)
    acc = (prev == testRots.flatten()).sum() / len(testRots.flatten())
    print(f"  k={k:2d} → {acc * 100:.1f}%")
    if acc > melhor_acc:
        melhor_acc, melhor_k = acc, k

print(f"\nAcurácia máxima: {melhor_acc * 100:.1f}% com k={melhor_k}")

# =============================================================================
# Q1.2 — Importância das características (usando grupoDados1.mat = Iris)
# =============================================================================
print("\nQ1.2 — Impacto de cada subconjunto de características:")

# grupoDados1.mat já é o dataset Iris com 4 features:
# sepal length, sepal width, petal length, petal width
feature_names = ['sepal length', 'sepal width', 'petal length', 'petal width']
X_train = grupoTrain
X_test  = grupoTest
y_train = trainRots.flatten()
y_test  = testRots.flatten()

print(f"Features: {feature_names}")

# Testa todas as combinações de 1, 2, 3 e 4 features com k=1
from itertools import combinations

melhor_combo, melhor_acc_combo = None, 0
for r in range(1, len(feature_names) + 1):
    for combo in combinations(range(len(feature_names)), r):
        X_tr = X_train[:, combo]
        X_te = X_test[:, combo]
        prev = meuKnn(X_tr, y_train.reshape(-1, 1), X_te, 1)
        acc = (prev == y_test).sum() / len(y_test)
        nomes = [feature_names[i] for i in combo]
        print(f"  Features {nomes}: {acc * 100:.1f}%")
        if acc > melhor_acc_combo:
            melhor_acc_combo = acc
            melhor_combo = nomes

print(f"\nMelhor subconjunto: {melhor_combo} → {melhor_acc_combo * 100:.1f}%")
