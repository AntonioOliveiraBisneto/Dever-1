verifica_palindromo=input("Manda uma palavra do balacobaco: ")
verifica_palindromo=verifica_palindromo.lower()
if verifica_palindromo==verifica_palindromo[::-1]:
    print("isso é um palindromo")
else:
    print("não é um palindromo")