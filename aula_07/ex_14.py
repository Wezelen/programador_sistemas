# Uma empresa de delivery deseja calcular automaticamente o valor da entrega de seus pedidos.

# Crie um algoritmo que solicite:
# - Nome do cliente.
# - Valor do pedido.
# - Distância da entrega em quilômetros.

# Regras:
# Se o pedido for igual ou superior a R$ 200,00, a entrega será gratuita.

# Caso contrário, será cobrado:

# Distância
# Taxa de entrega

# Até 5 km                        R$ 8,00
# Acima de 5 km até 15 km         R$ 15,00
# Acima de 15 km                  R$ 25,00

# Apresente o valor do pedido, a taxa de entrega e o total a pagar.

# Bônus avançado

# - Organize o sistema em duas classes:
# - Pedido: deverá armazenar as informações do pedido.
# Entrega: deverá calcular a taxa de entrega.
# Faça com que o pedido utilize o cálculo da classe de entrega para apresentar o valor final.