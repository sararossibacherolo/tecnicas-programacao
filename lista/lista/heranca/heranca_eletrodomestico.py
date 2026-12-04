class Eletrodomestico:
    def __init__(self, voltagem, preco):
        self.voltagem = voltagem
        self.preco = preco

    def descricao(self):
        return f"Este eletrodoméstico funciona com voltagem de {self.voltagem}V e custa R${self.preco}."


class Microondas(Eletrodomestico):
    def __init__(self, voltagem, preco, potencia):
        super().__init__(voltagem, preco)
        self.potencia = potencia

    def descricao(self):
        return f"Este micro-ondas funciona com voltagem de {self.voltagem}V, custa R${self.preco} e tem potência de {self.potencia}W."


# Exemplo de uso
meu_micro = Microondas(110, 450.00, 1200)
print(meu_micro.descricao())




eletrodomestico1 = Eletrodomestico(220, 500)
print(eletrodomestico1.descricao())
