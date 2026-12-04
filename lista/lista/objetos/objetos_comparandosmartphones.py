class Smartphone:
    def __init__(self, modelo, marca, bateria_atual):
        self.modelo = modelo
        self.marca = marca
        self.bateria_atual = bateria_atual

    def carregar(self, minutos):
        ganho=int(minutos /1.5)
        self.bateria_atual += ganho

        if self.bateria_atual >100:
            self.bateria_atual = 100

    def exibir_especificacoes(self):
        print(f"Smartphone: {self.modelo} da marca{self.marca}")
        print(f"Bateria atual: {self.bateria_atual}")
        print(f"-" * 35)

phone1 = Smartphone("Iphone 17", "Apple", 15)
phone2 = Smartphone("Galaxy S24", "Samsung", 30)

print(f"Estado inicial")
phone1.exibir_especificacoes()
phone2.exibir_especificacoes()

phone1.carregar(45)
phone2.carregar(30)

print(f"\n Após o carregamento")
phone1.exibir_especificacoes()
phone2.exibir_especificacoes()



