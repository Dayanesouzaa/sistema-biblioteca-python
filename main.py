from livro import Livro
from usuario import Usuario


livro1 = Livro(
    "O Senhor dos Anéis",
    "J.R.R. Tolkien",
    1954,
    True
)

livro2 = Livro(
    "Harry Potter",
    "J.K. Rowling",
    1997,
    True
)

usuario1 = Usuario("Dayane", 1)


while True:

    print("\n===== BIBLIOTECA =====")
    print("1 - Mostrar dados do usuário")
    print("2 - Mostrar livros")
    print("3 - Pegar livro")
    print("4 - Devolver livro")
    print("5 - Mostrar livro emprestado")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        usuario1.mostrar_dados()

    elif opcao == "2":
        livro1.mostrar_dados()
        print()
        livro2.mostrar_dados()

    elif opcao == "3":
        print("\nEscolha um livro:")
        print("1 - O Senhor dos Anéis")
        print("2 - Harry Potter")

        livro_escolhido = input("Digite o número do livro: ")

        if livro_escolhido == "1":
            usuario1.pegar_livro(livro1)

        elif livro_escolhido == "2":
            usuario1.pegar_livro(livro2)

        else:
            print("Livro inválido!")

    elif opcao == "4":
        usuario1.devolver_livro()

    elif opcao == "5":
        usuario1.mostrar_livro_emprestado()

    elif opcao == "0":
        print("Encerrando o sistema...")
        break

    else:
        print("Opção inválida!")