tarefas=[]
while True:
    print("\n--- LISTA DE TAREFAS ---")
    print("1. Adicionar tarefa")
    print("2. Listar tarefas")
    print("3. Marcar tarefa como concluída")
    print("4. Remover tarefa")
    print("5. Sair")

    opcao=input("Escolha uma opção: ")
    if not opcao.isdigit():
        print("Digite um número válido.")
        continue
    opcao=int(opcao)

    if opcao==1:
        nome=input("Digite o nome da tarefa: ")
        tarefas.append({"nome": nome, "feito": False})
        print("Tarefa adicionada!")

    elif opcao==2:
        if not tarefas:
            print("Nenhuma tarefa na lista.")
        else:
            for i, tarefa in enumerate(tarefas, 1):
                status = "FEITO" if tarefa["feito"] else "ESPERA"
                print(f"{i}. {tarefa['nome']} - {status}")

    elif opcao==3:
        if not tarefas:
            print("Não há tarefas para marcar.")
        else:
            for i, tarefa in enumerate(tarefas, 1):
                status = "FEITO" if tarefa["feito"] else "ESPERA"
                print(f"{i}. {tarefa['nome']} - {status}")
            escolha=input("Número da tarefa concluída: ")
            if escolha.isdigit():
                escolha=int(escolha)
                if 1<=escolha <= len(tarefas):
                    tarefas[escolha - 1]["feito"] = True
                    print("Tarefa marcada como concluída.")
                else:
                    print("Número inválido.")
            else:
                print("Digite um número válido.")

    elif opcao==4:
        if not tarefas:
            print("Não há tarefas para remover.")
        else:
            for i, tarefa in enumerate(tarefas, 1):
                status="FEITO" if tarefa["feito"] else "ESPERA"
                print(f"{i}. {tarefa['nome']} - {status}")
            escolha=input("Número da tarefa para remover: ")
            if escolha.isdigit():
                escolha=int(escolha)
                if 1<=escolha<=len(tarefas):
                    tarefas.pop(escolha - 1)
                    print("Tarefa removida.")
                else:
                    print("Número inválido.")
            else:
                print("Digite um número válido.")

    elif opcao==5:
        break

    else:
        print("Opção inválida.")