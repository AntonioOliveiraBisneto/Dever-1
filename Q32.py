def eh_primo(m):
    if m <= 1:
        return False
    for i in range(2, m):
        if m % i == 0:
            return False
    return True
numero_primo=int(input("diz um numero: "))
if eh_primo(numero_primo):
    print("É primo.")
else:
    print("Não é primo.")