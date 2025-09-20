
tarefas = {}


def adicionar_tarefa():
    nome = input("Digite o nome da tarefa: ")
    descricao = input("Digite a descrição da tarefa: ")
    prioridade = input("Digite a prioridade (alta, média, baixa): ")
    categoria = input("Digite a categoria da tarefa: ")

    tarefas[nome] = {
        "descricao": descricao,
        "prioridade": prioridade,
        "categoria": categoria,
        "concluida": False
    }
    print("Tarefa adicionada com sucesso!")


def listar_tarefas():
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
    else:
        for nome, info in tarefas.items():
            status = "Concluída" if info["concluida"] else "Pendente"
            print(f"\nTarefa: {nome}")
            print(f"Descrição: {info['descricao']}")
            print(f"Prioridade: {info['prioridade']}")
            print(f"Categoria: {info['categoria']}")
            print(f"Status: {status}")

def marcar_concluida():
    nome = input("Digite o nome da tarefa que deseja marcar como concluída: ")
    if nome in tarefas:
        tarefas[nome]["concluida"] = True
        print("Tarefa marcada como concluída!")
    else:
        print("Tarefa não encontrada.")

def listar_por_prioridade():
    prioridade = input("Digite a prioridade (alta, média, baixa): ")
    encontrou = False
    for nome, info in tarefas.items():
        if info["prioridade"] == prioridade:
            status = "Concluída" if info["concluida"] else "Pendente"
            print(f"\nTarefa: {nome}")
            print(f"Descrição: {info['descricao']}")
            print(f"Categoria: {info['categoria']}")
            print(f"Status: {status}")
            encontrou = True
    if not encontrou:
        print("Nenhuma tarefa com essa prioridade.")


def listar_por_categoria():
    categoria = input("Digite a categoria: ")
    encontrou = False
    for nome, info in tarefas.items():
        if info["categoria"] == categoria:
            status = "Concluída" if info["concluida"] else "Pendente"
            print(f"\nTarefa: {nome}")
            print(f"Descrição: {info['descricao']}")
            print(f"Prioridade: {info['prioridade']}")
            print(f"Status: {status}")
            encontrou = True
    if not encontrou:
        print("Nenhuma tarefa nessa categoria.")

def menu():
    while True:
        print("\nMenu de Tarefas:")
        print("1. Adicionar tarefa")
        print("2. Listar todas as tarefas")
        print("3. Marcar tarefa como concluída")
        print("4. Listar tarefas por prioridade")
        print("5. Listar tarefas por categoria")
        print("6. Sair")
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            adicionar_tarefa()
        elif opcao == "2":
            listar_tarefas()
        elif opcao == "3":
            marcar_concluida()
        elif opcao == "4":
            listar_por_prioridade()
        elif opcao == "5":
            listar_por_categoria()
        elif opcao == "6":
            print("Saindo...")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu()