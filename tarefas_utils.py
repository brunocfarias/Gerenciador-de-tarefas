def adicionar_tarefa(tarefas, nome_tarefa):
    tarefa = {"Tarefa": nome_tarefa, "concluida": False}
    tarefas.append(tarefa)
    print(f"\nTarefa '{nome_tarefa}' foi adicionada com sucesso!")
    return


def listar_tarefas(tarefas):
    print("\nLista de Tarefas:")
    for indice, tarefa in enumerate(tarefas, start=1):
        status = "✓" if tarefa["concluida"] else ""
        nome_tarefa = tarefa["Tarefa"]
        print(f"{indice}. [{status}] {nome_tarefa}")
    return


def validar_indice(tarefas, indice_tarefa):
    try:
        indice_ajustado = int(indice_tarefa) - 1
    except ValueError:
        print("Digite um número válido.")
        return None

    if 0 <= indice_ajustado < len(tarefas):
        return indice_ajustado

    print("Índice de tarefa inválido.")
    return None


def atualizar_nome_tarefa(tarefas, indice_ajustado, novo_nome):
    tarefas[indice_ajustado]["Tarefa"] = novo_nome
    print(f"Tarefa {indice_ajustado + 1} atualizada para '{novo_nome}' com sucesso!")
    return


def completar_tarefa(tarefas, indice_ajustado):
    tarefas[indice_ajustado]["concluida"] = True
    print(f"Tarefa {indice_ajustado + 1} marcada como concluída!")
    return


def deletar_tarefa(tarefas, indice_ajustado):
    if tarefas[indice_ajustado]["concluida"]:
        del tarefas[indice_ajustado]
        print(f"Tarefa {indice_ajustado + 1} deletada com sucesso!")
    else:
        print("A tarefa deve ser marcada como concluída antes de ser deletada.")



def salvar_tarefas(tarefas, filename="tarefas.json"):
    import json
    from pathlib import Path

    path = Path(__file__).parent / filename
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(tarefas, f, ensure_ascii=False, indent=2)
        print(f"Tarefas salvas em '{path}'.")
    except Exception as e:
        print(f"Erro ao salvar tarefas: {e}")


def carregar_tarefas(filename="tarefas.json"):
    import json
    from pathlib import Path

    path = Path(__file__).parent / filename
    try:
        with open(path, "r", encoding="utf-8") as f:
            tarefas = json.load(f)
            return tarefas
    except FileNotFoundError:
        return []
    except Exception as e:
        print(f"Erro ao carregar tarefas: {e}")
        return []
