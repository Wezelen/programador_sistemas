# String
nome_usuario = "Wezelen"
nome_02 = str("Wezelen")

# Int
idade = 28
idade_02 = int(28)

# Float
preco = 99.90
preco_02 = float(99.90)

# Boolean
maiorIdade = True
menorIdade = False

# array - Lista
compras = ["Arroz", "Feijão", "Macarrão", "Carne", "Frango", "Peixe", "Leite", "Ovos"]
valores = [1, 4.5, 6.7, -8.9, 10.0]

# Tupla
coordenadas = (10.0, 20.0, 30.0)
valores_fixos = ("Wezelen", 28, 99.90, True, compras, valores)

# Dicionário
ficha_usuario = {"nome": "Wezelen", "idade": 28, "maiorIdade": True, "ativo": False}

# Função
def apresentar(nome):
    print(f"Olá, meu nome é {nome}.")

apresentar(nome_usuario)

def somar(num1, num2):
    return num1 + num2

resultado = somar(5, 3)

# classe - utilizado em POO
class Usuario():
    def __init__(self, nome, idade, email):
        self.nome = nome
        self.idade = idade
        self.email = email
    def __str__(self):
        print(f"Olá, meu nome é {self.nome}!")

usuario_01 = Usuario("Wezelen", 28, "wezelen@example.com")