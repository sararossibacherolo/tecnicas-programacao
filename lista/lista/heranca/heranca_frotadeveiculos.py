class Veiculo:
    def __init__(self, marca, ano):
        self.marca = marca
        self.ano = ano

    def descricao(self):
        return f"Veículo da marca {self.marca}, ano {self.ano}."


class Caminhao(Veiculo):
    def __init__(self, marca, ano, capacidade_carga_toneladas):
        super().__init__(marca, ano)
        self.capacidade_carga_toneladas = capacidade_carga_toneladas

    def descricao(self):
        return (
            f"Caminhão da marca {self.marca}, ano {self.ano}, "
            f"com capacidade de carga de {self.capacidade_carga_toneladas} toneladas."
        )



veiculo1 = Veiculo("Toyota", 2020)
print(veiculo1.descricao())

meu_caminhao = Caminhao("Volvo", 2023, 25.5)
print(meu_caminhao.descricao())
