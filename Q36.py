limite_pares=int(input("Qual valor? "))
numeros=list(range(1, limite_pares+1))
pares_testador=[n for n in numeros if n%2==0]
print("Números pares:", pares_testador)