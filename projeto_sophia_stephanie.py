# Projeto: Sistema de Cadastro e Busca de Livros
# Estudante: Sophia Stephanie
# Linguagem: Python 3

# Lista de dicionarios: cada livro possui identificador e outros campos.
biblioteca = [
    {"codigo": "L001", "titulo": "O Pequeno Principe", "autor": "Antoine de Saint-Exupery", "ano": 1943, "disponivel": True},
    {"codigo": "L002", "titulo": "Dom Casmurro", "autor": "Machado de Assis", "ano": 1899, "disponivel": False},
    {"codigo": "L003", "titulo": "A Hora da Estrela", "autor": "Clarice Lispector", "ano": 1977, "disponivel": True}
]


def exibir_menu(lista):
    """Mostra o menu principal. Recebe a lista para manter o padrao das funcoes."""
    print("\n" + "=" * 48)
    print("       SISTEMA DE CADASTRO DE LIVROS")
    print("=" * 48)
    print(f"Livros cadastrados: {len(lista)}")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Buscar livro")
    print("4 - Remover livro")
    print("5 - Sair")
    print("=" * 48)


def buscar_indice(lista, identificador):
    """Faz busca sequencial pelo codigo ou titulo e retorna o indice; -1 se nao achar."""
    comparacoes = 0
    procurado = identificador.strip().casefold()

    for indice, livro in enumerate(lista):
        comparacoes += 1
        if (livro["codigo"].casefold() == procurado or
                livro["titulo"].casefold() == procurado):
            return indice, comparacoes

    return -1, comparacoes


def cadastrar(lista):
    """Le os dados e adiciona um livro com append()."""
    print("\n--- CADASTRAR LIVRO ---")
    codigo = input("Codigo unico (ex.: L004): ").strip().upper()

    if not codigo:
        print("Erro: o codigo nao pode ficar vazio.")
        return

    indice, _ = buscar_indice(lista, codigo)
    if indice != -1:
        print("Erro: ja existe um livro com esse codigo.")
        return

    titulo = input("Titulo: ").strip()
    autor = input("Autor: ").strip()

    if not titulo or not autor:
        print("Erro: titulo e autor sao obrigatorios.")
        return

    try:
        ano = int(input("Ano de publicacao: "))
        if ano < 0 or ano > 2026:
            print("Erro: informe um ano entre 0 e 2026.")
            return
    except ValueError:
        print("Erro: o ano precisa ser um numero inteiro.")
        return

    resposta = input("O livro esta disponivel? (s/n): ").strip().lower()
    if resposta not in ("s", "n"):
        print("Erro: responda somente s ou n.")
        return

    novo_livro = {
        "codigo": codigo,
        "titulo": titulo,
        "autor": autor,
        "ano": ano,
        "disponivel": resposta == "s"
    }

    lista.append(novo_livro)
    print("Livro cadastrado com sucesso!")


def listar(lista):
    """Exibe todos os livros de maneira organizada."""
    print("\n--- LIVROS CADASTRADOS ---")

    if len(lista) == 0:
        print("A biblioteca esta vazia.")
        return

    for livro in lista:
        situacao = "Disponivel" if livro["disponivel"] else "Emprestado"
        print("-" * 40)
        print(f"Codigo: {livro['codigo']}")
        print(f"Titulo: {livro['titulo']}")
        print(f"Autor: {livro['autor']}")
        print(f"Ano: {livro['ano']}")
        print(f"Situacao: {situacao}")
    print("-" * 40)


def buscar(lista):
    """Procura um livro pelo codigo ou pelo titulo."""
    print("\n--- BUSCAR LIVRO ---")
    if not lista:
        print("Nao ha livros cadastrados para buscar.")
        return

    identificador = input("Digite o codigo ou o titulo: ").strip()
    if not identificador:
        print("A busca nao pode ficar vazia.")
        return

    indice, comparacoes = buscar_indice(lista, identificador)

    if indice != -1:
        print("\nLivro encontrado:")
        livro = lista[indice]
        print(f"Codigo: {livro['codigo']}")
        print(f"Titulo: {livro['titulo']}")
        print(f"Autor: {livro['autor']}")
        print(f"Ano: {livro['ano']}")
        print("Situacao:", "Disponivel" if livro["disponivel"] else "Emprestado")
    else:
        print("Livro nao encontrado.")

    print(f"Comparacoes realizadas: {comparacoes}")


def remover(lista):
    """Remove um livro pelo codigo usando pop()."""
    print("\n--- REMOVER LIVRO ---")
    if not lista:
        print("A biblioteca esta vazia. Nao ha livros para remover.")
        return

    codigo = input("Digite o codigo do livro que deseja remover: ").strip()
    if not codigo:
        print("O codigo nao pode ficar vazio.")
        return

    indice, comparacoes = buscar_indice(lista, codigo)
    if indice == -1:
        print("Livro nao encontrado. Nada foi removido.")
    else:
        livro_removido = lista.pop(indice)
        print(f"Livro '{livro_removido['titulo']}' removido com sucesso.")

    print(f"Comparacoes realizadas: {comparacoes}")


def executar(lista):
    """Controla o menu com while ate o usuario escolher sair."""
    while True:
        exibir_menu(lista)
        opcao = input("Escolha uma opcao (1 a 5): ").strip()

        if opcao == "1":
            cadastrar(lista)
        elif opcao == "2":
            listar(lista)
        elif opcao == "3":
            buscar(lista)
        elif opcao == "4":
            remover(lista)
        elif opcao == "5":
            print("Programa encerrado. Ate mais!")
            break
        else:
            print("Opcao invalida. Escolha um numero de 1 a 5.")


# Este teste permite importar o arquivo sem iniciar o menu automaticamente.
if __name__ == "__main__":
    executar(biblioteca)
