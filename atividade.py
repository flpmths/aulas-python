print("### - Deposito Bancario - ###")

menu = """
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

while True:
    
    opcao = input(menu)
    
    #DEPOSITO 
    
    if opcao == 'd':
        valor = float(input("Digite um valor para Deposito: "))

        if valor > 0:
            saldo += valor
            extrato += f"Deposito: R$ {valor:.2f}\n"
            
        else:
            print("Operacao falhou! O valor informado e incorreto.")    


        print(f"\nSaldo disponivel: R$ {saldo:.2f}")


        #SAQUE

    elif opcao == 's':
        valor = float(input("Digite o valor de saque: "))
        
        excedeu_saldo = valor > saldo
        
        excedeu_limite = valor > limite

        excedeu_saques = numero_saques >= LIMITE_SAQUES
        
        if excedeu_saldo:
            print("Operacao falhou! Saldo indisponivel para saque.")

        elif excedeu_limite:
            print("Operacao falhou! Excedeu o valor disponivel para saque.")

        elif excedeu_saques:
            print("Operacao falhou! Excedeu limite para saques diarios.")        

        elif valor > 0:
            saldo -= valor
            extrato += f"Saque: R$ {valor:.2f}\n"
            numero_saques += 1

            print(f"\nSaque realizado no valor de: R$ {valor:.2f}\n")
            print(f"Saldo disponivel: R$ {saldo:.2f}\n")


        else:
            print("Operacao falhou! O valor informado e invalido")

        #EXTRATO

    elif opcao == 'e':

        print("#### --- Extrato --- ####\n")
        print("Nao foram realizadas movimentacoes." if not extrato else extrato)
        print(f"\nSaldo disponivel: R$ {saldo:.2f}")
        print("\n#######################")


    elif opcao == 'q':
        print("Saindo...")
        break


    else:
        print("Opcao invalida. Tente novamente a operacao desejada")