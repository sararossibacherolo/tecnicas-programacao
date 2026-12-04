class LivroBiblioteca:
    def __init__(self, titulo, autor, disponivel=True):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = disponivel

    def emprestar(self):
        if self.disponivel:
            self.disponivel = False
            print(f" Empréstimo do livro '{self.titulo}' realizado com sucesso!")
        else:
            print(f"Não foi possível emprestar: O livro '{self.titulo}' já está emprestado.")


livro1 = LivroBiblioteca("Dom Casmurro", "Machado de Assis")

print("--- Primeiros Teste de Empréstimo ---")
livro1.emprestar()
print(f"Atributo disponivel: {livro1.disponivel}\n")


print("--- Segundo Teste de Empréstimo (Consecutivo) ---")
livro1.emprestar()
print(f"Atributo disponivel: {livro1.disponivel}")