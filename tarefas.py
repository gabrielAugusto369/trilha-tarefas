import json
from pathlib import Path

ARQUIVO = Path("tarefas.json")


def carregar():
    """Lê as tarefas do arquivo. Se ele ainda não existe, devolve uma lista vazia."""
    if not ARQUIVO.exists():
        return []
    with ARQUIVO.open(encoding="utf-8") as f:
        return json.load(f)


def salvar(tarefas):
    """Grava a lista de tarefas no arquivo, em formato JSON."""
    with ARQUIVO.open("w", encoding="utf-8") as f:
        json.dump(tarefas, f, ensure_ascii=False, indent=2)


def adicionar(tarefas, titulo):
    tarefa = {"titulo": titulo, "feita": False}
    tarefas.append(tarefa)
    return tarefa


def listar(tarefas):
    if not tarefas:
        print("Nenhuma tarefa ainda.")
        return
    for numero, tarefa in enumerate(tarefas, start=1):
        marca = "x" if tarefa["feita"] else " "
        print(f"{numero}. [{marca}] {tarefa['titulo']}")


def concluir(tarefas, numero):
    tarefas[numero - 1]["feita"] = True


def main():
    tarefas = carregar()
    while True:
        print("\n1) Ver tarefas  2) Adicionar  3) Concluir  0) Sair")
        opcao = input("Escolha: ").strip()
        if opcao == "1":
            listar(tarefas)
        elif opcao == "2":
            titulo = input("Título da tarefa: ").strip()
            if titulo:
                adicionar(tarefas, titulo)
                salvar(tarefas)
        elif opcao == "3":
            listar(tarefas)
            numero = int(input("Número da tarefa: "))
            concluir(tarefas, numero)
            salvar(tarefas)
        elif opcao == "0":
            break


if __name__ == "__main__":
    main()