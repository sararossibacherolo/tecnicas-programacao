class Funcionario:
    def __init__(self, nome, cargo, salario):
        self.nome = nome
        self.cargo = cargo
        self.salario = salario

    def promover(self, novo_cargo, novo_salario):
        self.cargo = novo_cargo
        self.salario = novo_salario
        print(f"O(A) {self.nome} foi promovido(a) para {self.cargo} com o novo salário de R$ {self.salario:.2f}!")

funcionario = Funcionario("Ana Sofia", "Assistente Administrativo", 2500.00)


funcionario.promover("Analista financeiro", 4200.00)


print(f"Novo cargo: {funcionario.cargo} | Novo salário: R$ {funcionario.salario:.2f}")
