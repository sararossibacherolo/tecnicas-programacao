class LivroBiblioteca:
    def __init__(self, titulo, autor, disponivel=True):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = disponivel

    def emprestar(self):
        if self.disponivel:
            self.disponivel = False
            print(f"O livro '{self.titulo}' já se encontra emprestado.")


    def exibir_informacoes(self):
        status = "Disponível" if self.disponivel else "Emprestado"
        print(f"Livro: '{self.titulo}' | Autor(a): {self.autor} | Status: {status}")



meu_livro = LivroBiblioteca("Dom Quixote", "Miguel de Cervantes")

meu_livro.exibir_informacoes()
meu_livro.emprestar()
meu_livro.emprestar()
