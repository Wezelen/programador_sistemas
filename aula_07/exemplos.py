clima = input("Digite como está o clima")
if(clima == "chovendo"):
    print("vou levar o guarda-chuva!")
    
idade = 20
possuiIngresso = True
if(idade >= 18 and possuiIngresso):
    print("pode entrar")

possuiCartao = False
possuiDinheiro = True
if(possuiCartao or possuiDinheiro):
    print("Pagamento autorizado")

idade = int(input("Digite sua idade:"))
if(idade>= 18):
    print("Você pode tirar carteira de motorista.")
else:
    print("Você ainda não pode tirar carteira de motorista")

