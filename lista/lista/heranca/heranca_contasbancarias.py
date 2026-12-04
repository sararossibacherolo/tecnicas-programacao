class ContaBancaria:
    def __init__(self, titular, saldo=0.0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
        return self.saldo

    def sacar(self, valor):
        if 0 < valor <= self.saldo:
            self.saldo -= valor
            return True
        return False


class ContaPoupanca(ContaBancaria):
    def __init__(self, titular, saldo=0.0, taxa_rendimento=0.0):
        # Herda os atributos da classe base (ContaBancaria)
        super().__init__(titular, saldo)
        self.taxa_rendimento = taxa_rendimento

    def aplicar_rendimento(self):
        # Calcula o rendimento e soma ao saldo atual
        rendimento = self.saldo * self.taxa_rendimento
        self.saldo += rendimento
        return rendimento


# --- Exemplo de Uso ---
# Criando uma conta poupança para a Ana com R$ 1.000,00 e 1% de taxa de rendimento (0.01)
poupanca_ana = ContaPoupanca("Ana", 1000.00, 0.01)

print(f"Titular: {poupanca_ana.titular}")
print(f"Saldo inicial: R$ {poupanca_ana.saldo:.2f}")

# Aplicando o rendimento
poupanca_ana.aplicar_rendimento()

print(f"Saldo após o rendimento: R$ {poupanca_ana.saldo:.2f}")