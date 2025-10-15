from conta import Conta

contas = []  

def buscar_conta(agencia, numero_conta):
    for conta in contas:
        if conta.agencia == agencia and conta.numero_conta == numero_conta:
            return conta
    return None


while True:
    print("\n==============================")
    print("       💰 Yan's Bank 💰       ")
    print("==============================")
    print("1. Cadastro de conta")
    print("2. Consultar saldo")
    print("3. Consultar extrato")
    print("4. Sacar dinheiro")
    print("5. Depositar dinheiro")
    print("6. Sair")
    print("==============================")

    opcao = input("Escolha uma opção: ")

    match opcao:
        case "1":
            print("\n=== Cadastro de Conta ===")
            nome = input("Nome do titular: ")
            agencia = input("Agência: ")
            numero_conta = input("Número da conta: ")
            senha = input("Defina uma senha: ")

            if buscar_conta(agencia, numero_conta):
                print("Já existe uma conta com essa agência e número.")
            else:
                nova_conta = Conta(nome, numero_conta, agencia, senha)
                contas.append(nova_conta)
                print("Conta cadastrada com sucesso!")

        case "2":
            print("\n=== Consulta de Saldo ===")
            agencia = input("Agência: ")
            numero_conta = input("Número da conta: ")
            senha = input("Senha: ")

            conta = buscar_conta(agencia, numero_conta)
            if conta:
                conta.consultar_saldo(agencia, numero_conta, senha)
            else:
                print("Conta não encontrada.")

        case "3":
            print("\n=== Consulta de Extrato ===")
            agencia = input("Agência: ")
            numero_conta = input("Número da conta: ")
            senha = input("Senha: ")

            conta = buscar_conta(agencia, numero_conta)
            if conta:
                conta.consultar_extrato(agencia, numero_conta, senha)
            else:
                print("Conta não encontrada.")

        case "4":
            print("\n=== Saque ===")
            agencia = input("Agência: ")
            numero_conta = input("Número da conta: ")
            senha = input("Senha: ")
            valor = float(input("Valor do saque: R$"))

            conta = buscar_conta(agencia, numero_conta)
            if conta:
                conta.sacar(agencia, numero_conta, senha, valor)
            else:
                print("Conta não encontrada.")

        case "5":
            print("\n=== Depósito ===")
            agencia = input("Agência: ")
            numero_conta = input("Número da conta: ")
            valor = float(input("Valor do depósito: R$"))

            conta = buscar_conta(agencia, numero_conta)
            if conta:
                conta.depositar(agencia, numero_conta, valor)
            else:
                print("Conta não encontrada.")

        case "6":
            print("\nObrigado por usar o Yan's Bank!")
            print("Encerrando o sistema...\n")
            break

        case _:
            print("Opção inválida! Tente novamente.")