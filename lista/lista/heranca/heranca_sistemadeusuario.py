class Usuario:
    def __init__(self, nome, email):
        self.nome = nome
        self.email = email

    def exibirInformacoes(self):
        print(f"Nome: {self.nome}, Email: {self.email}")

class Administrador:
    def __init__(self, nome:str, email: str, nivel_acesso:str):
        super().__init__(nome, email)
        self.nivel_acesso = nivel_acesso

    def exibirPermissao(self):
        print(f"Permissões especiais para o administrador: {self.nome}:")
        print(f"Nivel Acesso: {self.nivel_acesso}")
admin = Administrador("Paris Galler", "paris.admin@biblioteca.com", "Mater / Total")

print("Painel de Sistema")
admin.exibirInformacoes()
admin.exibirPermissao()


