def fatorial(k):
    if k==0 or k==1:
        return 1
    return k*fatorial(k-1)
numero_factorio=int(input("Qual fatorial: "))
if numero_factorio < 0:
    print("negativo? da não.")
else:
    print("Fatorial:", fatorial(numero_factorio))