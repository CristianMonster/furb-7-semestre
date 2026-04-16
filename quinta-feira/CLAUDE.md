# Contexto do Projeto

Curso de Ciência da Computação — FURB  
Disciplina: Processamento de Imagens  
Professor: Aurélio Hoppe

## Formato dos exercícios

Os trabalhos pedem para **replicar um artigo científico** implementando as técnicas descritas.  
O enunciado padrão é:
> "Os operadores morfológicos incluem, mas não se limitam a: erosão, dilatação, abertura, fechamento e transformações derivadas. A implementação deve ser acompanhada de testes e exemplos que demonstrem o funcionamento correto das técnicas."

## O que sempre verificar

**Contra o artigo:**
- Implementar exatamente o pipeline descrito no artigo
- Não adicionar operações que o artigo não menciona sem justificativa

**Contra o material da aula (01. Operadores Morfológicos.pdf):**
- Dilatação, Erosão, Abertura, Fechamento
- Top-hat por Abertura: `imagem - abertura`
- Top-hat por Fechamento: `fechamento - imagem` (no OpenCV: `MORPH_BLACKHAT`)
- Realce de Contraste: `(imagem + top-hat abertura) - top-hat fechamento`
- Usar terminologia do professor, não termos em inglês como "Black-hat"

**Contra outros alunos (plágio):**
- Verificar funções auxiliares — são as que mais ficam iguais entre alunos
- Parâmetros de funções (ordem, nomes, lógica de detecção automática vs flag manual)
- Variáveis internas com nomes descritivos em português
- `np.where` multi-linha em vez de uma linha só
- `preencher` com flood fill pelos 4 cantos é mais robusto que só (0,0)

## Decisões técnicas deste trabalho

### `fuzzy(img)`
Usa `float32` explícito e `np.where` multi-linha com variáveis descritivas:
```python
def fuzzy(img):
    normalizado = img.astype(np.float32) / 255.0
    realcado = np.where(
        normalizado <= 0.5,
        2 * normalizado**2,
        1 - 2 * (1 - normalizado)**2
    )
    return (realcado * 255).astype(np.uint8)
```

### `preencher(img)`
Flood fill pelos 4 cantos — mais robusto que usar só (0,0):
```python
def preencher(img):
    h, w = img.shape
    fundo = img.copy()
    for ponto in [(0, 0), (0, h-1), (w-1, 0), (w-1, h-1)]:
        mascara = np.zeros((h + 2, w + 2), np.uint8)
        cv2.floodFill(fundo, mascara, ponto, 255)
    return cv2.bitwise_or(img, cv2.bitwise_not(fundo))
```

### `mostrar(titulo, img)`
Detecta automaticamente se a imagem é colorida via `img.ndim`:
```python
def mostrar(titulo, img):
    plt.title(titulo)
    if img.ndim == 3:
        plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    else:
        plt.imshow(img, cmap='gray')
    plt.axis('off')
    plt.show()
```

## O que evitar

- Espaçamento alinhado em variáveis (`kernel_a   = ...`) — parece gerado por IA
- Referências formais em comentários como `(Sec. 2.2)` — parece gerado por IA
- Bullet points e negrito excessivo em células markdown — simplificar
- Adicionar seções que não estão no artigo nem no material sem o professor pedir
- Gradiente morfológico não está no material da aula — não incluir por padrão
