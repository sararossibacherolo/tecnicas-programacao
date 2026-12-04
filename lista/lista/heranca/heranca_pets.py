class Animal:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def emitir_som(self):
        return "O animal emite um som."


class Gato(Animal):
    def __init__(self, nome, idade, raca):
        super().__init__(nome, idade)
        self.raca = raca

    def emitir_som(self):
        return "Miau!"



meu_gato = Gato("Mingau", 3, "Persa")

print(f"Nome: {meu_gato.nome}")
print(f"Idade: {meu_gato.idade} anos")
print(f"Raça: {meu_gato.raca}")
print(f"Som do gato: {meu_gato.emitir_som()}")