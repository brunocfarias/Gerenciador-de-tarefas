# Gerenciador de Tarefas

Pequeno gerenciador de tarefas em Python com interface de menu no terminal. O programa permite adicionar, listar, atualizar, marcar como concluída e deletar tarefas, usando um arquivo JSON (`tarefas.json`) para armazenar os dados.

## Funcionalidades

- Adicionar novas tarefas
- Listar todas as tarefas cadastradas
- Atualizar o nome de uma tarefa existente
- Marcar tarefas como concluídas
- Deletar tarefas concluídas
- Persistência em arquivo JSON

## Como usar

1. Execute o script principal:

```bash
python gerenciador.py
```

2. Escolha a opção desejada no menu:

- `1` para adicionar tarefa
- `2` para listar tarefas
- `3` para atualizar tarefa
- `4` para marcar tarefa como concluída
- `5` para deletar tarefa concluída
- `6` para sair

3. O arquivo `tarefas.json` guarda as tarefas entre execuções.

## Requisitos

- Python 3

## Estrutura do projeto

- `gerenciador.py`: script principal com o menu interativo
- `tarefas_utils.py`: funções de manipulação de tarefas e persistência
- `tarefas.json`: arquivo de dados usado pelo programa
- `.gitignore`: ignora arquivos compilados do Python
