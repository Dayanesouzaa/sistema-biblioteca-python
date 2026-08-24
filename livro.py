class Livro:

    def __init__(self, titulo, autor, ano, disponivel):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.disponivel = disponivel

    def emprestar(self):
        if self.disponivel == True:
            self.disponivel = False
            print("Livro emprestado com sucesso!")
        else:
            print("Livro indisponível!")

    def devolver(self):
        if self.disponivel == False:
            self.disponivel = True
            print("Livro devolvido com sucesso!")
        else:
            print("Livro já está disponível!")

    def mostrar_dados(self):
        print(f"Livro: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Ano: {self.ano}")
        print(f"Disponível: {self.disponivel}")