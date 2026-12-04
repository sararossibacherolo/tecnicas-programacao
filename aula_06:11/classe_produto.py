class Produto:
     def __init__(self, nome, preco, quantidade_estoque):
         self.nome = nome
         self.preco = preco
         self.quantidade_estoque = quantidade_estoque

     def valor_total_estoque(self):
         return self.preco * self.quantidade_estoque


meu_produto = Produto("Arroz", 37, 100)
total = meu_produto.valor_total_estoque()
print(f'Produto: {meu_produto.nome}')
print(f"Valor do produto: {meu_produto.preco}")
print(f'Valor total em estoque: R${total:.2f}')
