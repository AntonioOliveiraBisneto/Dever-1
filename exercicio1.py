frutas=["maça", "banana", "laranja"]
print(frutas[1])

frutas.append("uva")
frutas.remove("banana")
print(frutas)

#

numeros=[]
for i in range(1,11):
    numeros.append(i)
print(numeros)

if 7 in numeros:
    print("sim")
else:
    print("não")

print(numeros[:3])

#

nota=[8.5, 7.0, 9.5, 6.0]
nota.sort(reverse=True)
print(nota)

#

repetido=numeros.count(5)
print(f"O número 5 aparece {repetido} vez(es)")

print(numeros[::-1])

#

quadrado=[i**2 for i in range(1,9)]
print(quadrado)

#

palavra=["python", "lista", "exercicio", "legal"]
cinco_letras=[i for i in palavra if len(i)>=5]
print(cinco_letras)

#

lista_a=[1,2,3]
lista_b=[4,5,6]
lista_a_b=lista_a.__add__(lista_b)
print(lista_a_b)

#

lista_repetida=[1, 2, 2, 3, 4, 4, 5]
lista_resultado=[]
for i in lista_repetida:
    if i not in lista_resultado:
        lista_resultado.append(i)
print(lista_resultado)

#

def maior_menor(lista):
    return max(lista), min(lista)
lista_maior_menor=[1,2,3,4,5,6,7,8,9]
maior, menor=maior_menor(lista_maior_menor)
print(maior, menor)

#

lista_matriz=[
    [1, 2, 3],
    [4, 5, 6]
]
print(lista_matriz[0][1])

#

import copy
matriz_original=[[1,2],[3,4]]
matriz_copia=copy.deepcopy(matriz_original)
matriz_copia[0][0]=4
print(f"{matriz_original} original, {matriz_copia} copia(alterada)")

#

lsita_pares=[]
for i in range(0,21):
    if i%2==0:
        lsita_pares.append(i)
print(lsita_pares)

#

def lista_igual(lista1, lista2):
    return sorted(lista1) == sorted(lista2)
lista_1=[1, 2, 3, 4]
lista_2=[4, 3, 2, 1]
print(lista_igual(lista_1, lista_2))

#

import random

lista_total=[random.randint(1, 100) for i in range(10)]
par=[]
for i in lista_total:
    if i%2==0:
        par.append(i)
par_ordenado=sorted(par)
print(lista_total)
print(par_ordenado)

#

numero_5=[1,2,3,4,5,6,7,8,9,10]
for i in numero_5[:]:
    if i<5:
        numero_5.remove(i)
print(numero_5)

#

def soma_acumulada(lista):
    resultado_soma=[]
    soma=0
    for i in lista:
        soma+=i
        resultado_soma.append(soma)
    return resultado_soma
numeros_teste_soma=[1, 2, 3]
print(soma_acumulada(numeros))