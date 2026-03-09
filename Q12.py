numeroUm=float(input("Qual o primeiro número: "))
numeroDois=float(input("Qual o segundo número: "))
numeroTres=float(input("Qual o teceiro número: "))
if numeroUm>numeroDois>numeroTres or numeroUm>numeroTres>numeroDois:
    print(numeroUm)
elif numeroDois>numeroUm>numeroTres or numeroDois>numeroTres>numeroUm:
    print(numeroDois)
elif numeroTres>numeroDois>numeroUm or numeroTres>numeroUm>numeroDois:
    print(numeroTres)
elif numeroTres==numeroDois==numeroUm:
    print(numeroUm, numeroDois, numeroTres)