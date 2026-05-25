from tarefas_utils import (
    adicionar_tarefa,
    listar_tarefas,
    validar_indice,
    atualizar_nome_tarefa,
    completar_tarefa,
    deletar_tarefa,
    salvar_tarefas,
    carregar_tarefas,
)


tarefas = carregar_tarefas()

while True:
    print("\nMenu do gerenciador de tarefas"
      "\n1 - Adicionar tarefa"
      "\n2 - Listar tarefas"
      "\n3 - Atualizar tarefa"
      "\n4 - Marcar tarefa como concluída"
      "\n5 - Deletar tarefa concluidas"
      "\n6 - Sair")

    
    escolha = input("Escolha uma opção: ")

    if escolha == "1":
        nome_tarefa = input("Digite o nome da tarefa: ")
        adicionar_tarefa(tarefas, nome_tarefa=nome_tarefa)
        salvar_tarefas(tarefas)
       
    elif escolha == "2":
        listar_tarefas(tarefas)

    elif escolha == "3":
        listar_tarefas(tarefas)
        indice_tarefa = input("Digite o número da tarefa que deseja atualizar: ")
        indice_ajustado = validar_indice(tarefas, indice_tarefa)
        if indice_ajustado is not None:
            if tarefas[indice_ajustado]["concluida"]:
                print(f"Observação: A tarefa {indice_tarefa} já estava marcada como concluída.")
            else:
                novo_nome = input("Digite o novo nome da tarefa: ")
                atualizar_nome_tarefa(tarefas, indice_ajustado, novo_nome)
                salvar_tarefas(tarefas)

    elif escolha == "4":
        listar_tarefas(tarefas)
        indice_tarefa = input("Digite o número da tarefa que deseja marcar como concluída: ")
        indice_ajustado = validar_indice(tarefas, indice_tarefa)
        if indice_ajustado is not None:
            if tarefas[indice_ajustado]["concluida"]:
                print(f"Observação: A tarefa {indice_tarefa} já estava marcada como concluída.")
            else:
                completar_tarefa(tarefas, indice_ajustado)
                salvar_tarefas(tarefas)

    elif escolha == "5":
        if not tarefas:
                print("Não há tarefas para deletar.")
                continue
        else:
            indice_tarefa = input("Digite o número da tarefa que deseja deletar: ")
            deletar_tarefa(tarefas, indice_tarefa)
            print("Tarefa deletada com sucesso!")
            salvar_tarefas(tarefas)
            listar_tarefas(tarefas)

    elif escolha == "6":
        salvar_tarefas(tarefas)
        break
    
    else: 
        print("Opção inválida. Por favor, escolha uma opção válida.")

print("Obrigado por usar o gerenciador de tarefas!")