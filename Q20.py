nao_inverso=int(input("Número: "))
invertido=0
while nao_inverso>0:
    ultimo=nao_inverso%10
    invertido=invertido*10+ultimo
    nao_inverso=nao_inverso//10
print(invertido)