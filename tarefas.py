tarefas = []

while True:
    print("\n--- GERENCIADOR DE TAREFAS ---")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        tarefa = input("Digite a tarefa: ")
        tarefas.append(tarefa)
        print("Tarefa adicionada com sucesso!")

    elif opcao == "2":
        if not tarefas:
            print("Nenhuma tarefa cadastrada.")
        else:
            for i, t in enumerate(tarefas, start=1):
                print(f"{i}. {t}")

    elif opcao == "3":
        print("Encerrando o programa.")
        break

    else:
        print("Opção inválida.")
