n_dado=int(input("me fale um número: "))
soma_n=n_dado/2*(1+n_dado)
print(soma_n)

#ou

numero=int(input("numero: "))
contador_n=1
mais_n=0
while contador_n<=numero:
    mais_n=contador_n+mais_n
    contador_n+=1
print(mais_n)