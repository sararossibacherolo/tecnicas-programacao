class Produtos:
    def __init__(self, nome, preco, estoque):
        self.nome = nome
        self.preco = preco
        self.estoque = estoque

    def valor_total_estoque (self):
        return self.preco * self.estoque


produto1 = Produtos ("Lápis", 2, 100)
produto2 = Produtos("Borracha", 4, 50)
produto3 = Produtos("Apontador", 6, 20)

print(f"Produto:{produto1.nome}")
print(f"Valor total do estoque: R${produto1.valor_total_estoque(): .2f}\n")

print(f"Produto: {produto2.nome}")
print(f"Valor total do estoque: R${produto2.valor_total_estoque(): .2f}\n")

print(f"Produto:{produto3.nome}")
print(f"Valor total do estoque: R${produto3.valor_total_estoque():.2f}\n")
