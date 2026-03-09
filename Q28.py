numeros_contador=list(map(int, input("Manda numeros: ").split()))
numero_procurado=int(input("Qual número você quer contar? "))
quantidade=numeros_contador.count(numero_procurado)
print(f"{numero_procurado} aparece {quantidade} vez(es).")