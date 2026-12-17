# Exercício 4

# Crie um algoritmo que receba o valor do
# saldo e também o valor desejado para
# saque, verifique:


# Se houver saldo suficiente


# Resposta:


# Saque autorizado.


saldo = float(input("Saldo da conta: "))
saque = float(input("Valor desejado para saque: "))

if(saque <= saldo):
    print("Saque autorizado")
else:
    print("Saldo insuficiente")
