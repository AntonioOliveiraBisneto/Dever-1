try:
    divisor = int(input("um número: "))
    dividendo = int(input("outro número: "))
    resultado_divisão = divisor / dividendo
    print("Resultado:", resultado_divisão)
except ZeroDivisionError:
    print("erro, por zero não né.")
except ValueError:
    print("erro, apenas numeros.")