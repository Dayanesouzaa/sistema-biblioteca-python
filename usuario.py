class Usuario:
    
    def __init__(self, nome, id_usuario):
        self.nome = nome
        self.id_usuario = id_usuario
        self.livro_emprestado = None
        
    def mostrar_dados(self):
        print(f"Nome: {self.nome}")
        print(f"ID: {self.id_usuario}")
        
    def pegar_livro(self, livro):
        
        if self.livro_emprestado is not None:
            print("Você já possui um livro empretado!")
            return
        
        if livro.disponivel == True:
            self.livro_emprestado = livro
            livro.disponivel = False
            print("Livro emprestado com sucesso!")
              
        else:
            print("Livro indisponível!")
    
    def devolver_livro(self):
    
            if self.livro_emprestado is None:
                print("Você não possui nenhum livro emprestado.")
                return
    
            self.livro_emprestado.devolver()
            self.livro_emprestado = None
            
            
    def mostrar_livro_emprestado(self):
        if self.livro_emprestado is None:
            print("Nenhum livro emprestado.")
        
        else:
            print(f"você está com o livro: {self.livro_emprestado.titulo}")
            
    