# Projeto AV1 - Sistema de Cadastro e Busca de Livros
# Estudante: Sophia Stephanie
# Linguagem: Python 3

biblioteca = [
    {"codigo": "L001", "titulo": "O Pequeno Principe", "autor": "Antoine de Saint-Exupery", "quantidade": 4},
    {"codigo": "L002", "titulo": "A Bolsa Amarela", "autor": "Lygia Bojunga", "quantidade": 2},
    {"codigo": "L003", "titulo": "Dom Casmurro", "autor": "Machado de Assis", "quantidade": 3}
]


def exibir_menu():
    print("\n========== BIBLIOTECA ==========")
    print("Estudante: Sophia Stephanie")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Buscar livro")
    print("4 - Remover livro")
    print("5 - Sair")
    return input("Escolha uma opcao: ").strip()


def buscar_indice(lista, identificador):
    # Busca sequencial: verifica um livro de cada vez.
    for indice in range(len(lista)):
        if (lista[indice]["codigo"].lower() == identificador.lower()
                or lista[indice]["titulo"].lower() == identificador.lower()):
            return indice
    return -1


def cadastrar(lista):
    print("\n--- Cadastro de livro ---")
    codigo = input("Codigo: ").strip()
    if codigo == "":
        print("O codigo nao pode ficar vazio.")
        return

    if buscar_indice(lista, codigo) != -1:
        print("Ja existe um livro com esse codigo.")
        return

    titulo = input("Titulo: ").strip()
    autor = input("Autor: ").strip()

    if titulo == "" or autor == "":
        print("Titulo e autor nao podem ficar vazios.")
        return

    try:
        quantidade = int(input("Quantidade de exemplares: "))
        if quantidade < 0:
            print("A quantidade nao pode ser negativa.")
            return
    except ValueError:
        print("Digite um numero inteiro para a quantidade.")
        return

    livro = {
        "codigo": codigo,
        "titulo": titulo,
        "autor": autor,
        "quantidade": quantidade
    }
    lista.append(livro)
    print("Livro cadastrado com sucesso!")


def listar(lista):
    print("\n--- Livros cadastrados ---")
    if len(lista) == 0:
        print("A biblioteca esta vazia.")
        return

    for livro in lista:
        print("------------------------------")
        print("Codigo:", livro["codigo"])
        print("Titulo:", livro["titulo"])
        print("Autor:", livro["autor"])
        print("Quantidade:", livro["quantidade"])


def buscar(lista):
    if len(lista) == 0:
        print("A biblioteca esta vazia.")
        return

    identificador = input("Digite o codigo ou titulo do livro: ").strip()
    indice = buscar_indice(lista, identificador)

    if indice == -1:
        print("Livro nao encontrado.")
    else:
        livro = lista[indice]
        print("Livro encontrado!")
        print("Codigo:", livro["codigo"])
        print("Titulo:", livro["titulo"])
        print("Autor:", livro["autor"])
        print("Quantidade:", livro["quantidade"])


def remover(lista):
    if len(lista) == 0:
        print("Nao ha livros para remover.")
        return

    identificador = input("Digite o codigo ou titulo do livro que deseja remover: ").strip()
    indice = buscar_indice(lista, identificador)

    if indice == -1:
        print("Livro nao encontrado. Nada foi removido.")
    else:
        livro_removido = lista.pop(indice)
        print("Livro removido:", livro_removido["titulo"])


def executar():
    opcao = ""

    # O menu continua aparecendo ate a pessoa escolher sair.
    while opcao != "5":
        opcao = exibir_menu()

        if opcao == "1":
            cadastrar(biblioteca)
        elif opcao == "2":
            listar(biblioteca)
        elif opcao == "3":
            buscar(biblioteca)
        elif opcao == "4":
            remover(biblioteca)
        elif opcao == "5":
            print("Programa encerrado. Obrigada!")
        else:
            print("Opcao invalida. Escolha de 1 a 5.")


# Inicia o programa.
if __name__ == "__main__":
    executar()
