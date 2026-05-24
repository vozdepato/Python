print("=== Salão Beleza Total ===")
print()

nome = input("Digite seu nome: ")

print()
print("Serviços disponíveis:")
print("1 - Corte Feminino - R$ 50")
print("2 - Escova - R$ 35")

opcao = input("Escolha o número do serviço: ")

print()

if opcao == "1":
    servico = "Corte Feminino"
    preco = 50

elif opcao == "2":
    servico = "Escova"
    preco = 35

else:
    print("Opção inválida!")
    exit()

agendamento = input("Digite o horário desejado (Ex: 14:30): ")

print()
print("=== AGENDAMENTO CONFIRMADO ===")
print("Cliente:", nome)
print("Serviço:", servico)
print("Valor: R$", preco)
print("Horário:", agendamento)

print()
print("Obrigado por agendar conosco!")