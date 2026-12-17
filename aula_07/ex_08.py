# Exercício 8

# Crie um algoritmo que receba a idade de
# uma pessoa e autorização para jogar,
# verifique:


# Se idade >= 16 or possuir autorização


# Resposta:


# Acesso permitido.
# Acesso Negado


idade = int(input("Idade: "))
autorizacao = True

if(idade >= 16 or autorizacao):
    print("Aceso Permitido.")
else:
    print("Acesso Negado.")