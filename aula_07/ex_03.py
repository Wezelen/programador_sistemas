# Exercício 3

# Crie um algoritmo que receba o valor da
# compra do usuário e verifique:


# Se a compra é maior ou igual a R$200
# aplique 10% de desconto.


# Resposta:


# Cliente recebeu desconto.

# Valor da compra inteira.

# Valor da compra com desconto.

vCompra = float(input("Digite o valor da compra: "))
if(vCompra >= 200):
    print("Recebeu desconto")
    print(f"valor sem desconto: R$: {vCompra:.2f}")
    print(f"valor com desconto: R$: {vCompra * 0.9:.2f}")
else:
    print(f"Valor da compra {vCompra:.2f}")