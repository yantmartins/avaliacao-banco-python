class Pessoa:
    def __init__(self, nome):
        self.nome = nome


class Conta(Pessoa):
    def __init__(self, nome, numero_conta, agencia, senha):
        super().__init__(nome)
        self.numero_conta = numero_conta
        self.agencia = agencia
        self.saldo = 0.0
        self.extrato = []
        self.__senha = senha  

    
    def autenticar(self, agencia, numero_conta, senha):
        return self.agencia == agencia and self.numero_conta == numero_conta and self.__senha == senha

    
    def depositar(self, agencia, numero_conta, valor):
        if self.agencia == agencia and self.numero_conta == numero_conta:
            if valor > 0:
                self.saldo += valor
                self.extrato.append(f"Depósito de R${valor:.2f}")
                print(f"Depósito de R${valor:.2f} realizado com sucesso!")
            else:
                print("Valor inválido para depósito.")
        else:
            print("Agência ou conta incorretas.")

   
    def sacar(self, agencia, numero_conta, senha, valor):
        if self.autenticar(agencia, numero_conta, senha):
            if 0 < valor <= self.saldo:
                self.saldo -= valor
                self.extrato.append(f"Saque de R${valor:.2f}")
                print(f"Saque de R${valor:.2f} realizado com sucesso!")
            else:
                print("Saldo insuficiente ou valor inválido.")
        else:
            print("Autenticação falhou. Verifique agência, conta ou senha.")

    def consultar_saldo(self, agencia, numero_conta, senha):
        if self.autenticar(agencia, numero_conta, senha):
            print(f"Saldo atual: R${self.saldo:.2f}")
        else:
            print("Autenticação falhou. Verifique os dados informados.")

    def consultar_extrato(self, agencia, numero_conta, senha):
        if self.autenticar(agencia, numero_conta, senha):
            print("\n===== EXTRATO =====")
            if not self.extrato:
                print("Nenhuma movimentação.")
            else:
                for mov in self.extrato:
                    print(mov)
            print(f"Saldo atual: R${self.saldo:.2f}")
        else:
            print("Autenticação falhou. Verifique os dados informados.")