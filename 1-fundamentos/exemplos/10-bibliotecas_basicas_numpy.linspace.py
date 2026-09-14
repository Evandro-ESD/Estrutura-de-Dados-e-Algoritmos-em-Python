"""
numpy.linspace

Retorna números igualmente espaçados dentro de um intervalo especificado.

A função retorna num amostras igualmente espaçadas, calculadas dentro do intervalo entre start e stop.

O ponto final do intervalo pode opcionalmente ser excluído.

Parâmetros
start : array_like

Valor inicial da sequência.

Pode ser um número ou um array.

stop : array_like

Valor final da sequência, a menos que endpoint seja definido como False.

Quando endpoint=False, o valor stop não será incluído na sequência.

Nesse caso, o tamanho do passo será diferente.

num : int, opcional

Quantidade de amostras que serão geradas.

O valor padrão é 50.

Deve ser um número inteiro não negativo.

endpoint : bool, opcional

Define se o valor stop será incluído na sequência.

True: stop será incluído. Padrão.
False: stop não será incluído.

Exemplo:

np.linspace(2, 3, num=5, endpoint=True)

Resultado:

[2.   2.25 2.5  2.75 3.  ]

Com endpoint=False:

np.linspace(2, 3, num=5, endpoint=False)

Resultado:

[2.  2.2 2.4 2.6 2.8]
retstep : bool, opcional

Define se a função deverá retornar também o tamanho do intervalo entre as amostras.

False: retorna somente o array. Padrão.
True: retorna uma tupla contendo:
(amostras, passo)

Exemplo:

np.linspace(2, 3, num=5, retstep=True)

Resultado:

(array([2.  , 2.25, 2.5 , 2.75, 3.  ]), 0.25)

Nesse caso:

sequência: [2.00, 2.25, 2.50, 2.75, 3.00]
passo: 0.25
dtype : dtype, opcional

Define o tipo dos valores retornados.

Se dtype não for informado, o tipo será inferido a partir de start e stop.

O tipo inferido nunca será inteiro. Mesmo que os valores fornecidos sejam inteiros, o resultado será do tipo float.

Por exemplo:

np.linspace(1, 5, 5)

retorna:

[1. 2. 3. 4. 5.]

e não:

[1 2 3 4 5]
axis : int, opcional

Define o eixo no qual as amostras serão armazenadas.

Esse parâmetro é relevante quando start ou stop são arrays.

O valor padrão é 0, fazendo com que as amostras sejam adicionadas em um novo eixo no início.

Utilize -1 para adicionar o eixo no final.

device : str, opcional

Define o dispositivo onde o array será criado.

O valor padrão é None.

Esse parâmetro existe principalmente para compatibilidade com a Array API.

Quando informado, deve ser:

device="cpu"
Retorno
samples : ndarray

Retorna um ndarray contendo num valores igualmente espaçados.

Quando endpoint=True, os valores estarão no intervalo fechado:

[start, stop]

Ou seja, start e stop são incluídos.

Quando endpoint=False, os valores estarão no intervalo:

[start, stop)

Ou seja, start é incluído, mas stop não.

step : float

Retorna o tamanho do espaçamento entre os valores.

Esse segundo valor somente é retornado quando:

retstep=True
Exemplos
Exemplo básico
import numpy as np

valores = np.linspace(2, 3, num=5)

print(valores)

Resultado:

[2.   2.25 2.5  2.75 3.  ]

Observe que foram criados 5 valores, igualmente espaçados entre 2 e 3.

Podemos visualizar:

2 ─── 2.25 ─── 2.5 ─── 2.75 ─── 3
Excluindo o valor final
np.linspace(2, 3, num=5, endpoint=False)

Resultado:

[2.  2.2 2.4 2.6 2.8]

Observe que o 3 não aparece.

2 ─── 2.2 ─── 2.4 ─── 2.6 ─── 2.8
                                    ↑
                                não chega a 3
Obtendo o passo
valores, passo = np.linspace(
    2,
    3,
    num=5,
    retstep=True
)

print(valores)
print(passo)

Resultado:

[2.   2.25 2.5  2.75 3.  ]
0.25

Isso significa que cada valor está separado por 0.25.

linspace x arange

A documentação também recomenda observar a diferença entre linspace e arange.

linspace

Você informa quantos valores deseja:

np.linspace(0, 10, 5)

Resultado:

[ 0.   2.5  5.   7.5 10. ]

Aqui você disse:

"Quero 5 valores entre 0 e 10."

arange

Você informa qual deve ser o passo:

np.arange(0, 10, 2)

Resultado:

[0 2 4 6 8]

Aqui você disse:

"Quero valores começando em 0, avançando de 2 em 2."

Uma forma simples de memorizar:

linspace → quantidade de valores
arange   → tamanho do passo
linspace x geomspace x logspace
Função	Como distribui os valores
linspace	Espaçamento linear
arange	Utiliza um passo definido
geomspace	Espaçamento geométrico
logspace	Espaçamento logarítmico

Por exemplo, linspace é especialmente útil quando você precisa dividir um intervalo em uma quantidade específica de partes/amostras.

Isso é bastante útil em gráficos, cálculos numéricos e também para trabalhar com coordenadas — por exemplo, gerar pontos intermediários ao longo de uma linha ou trecho de uma rua.
"""
