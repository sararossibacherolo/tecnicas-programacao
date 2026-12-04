class Email:
    def __init__(self, remetente, destinatario, assunto):
        self.remetente = remetente
        self.destinatario = destinatario
        self.assunto = assunto

    def enviar(self):
        print(f"O {self.assunto} enviado para {self.destinatario}, enviado por: {self.remetente}")

meu_email = Email ("Lucar Norder", "José Bianchi", "Atualização do projeto – Alinhamento semanal")
meu_email.enviar()
