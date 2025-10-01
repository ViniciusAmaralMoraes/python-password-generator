import random

letras_minusculas = 'abcdefghijklmnopqrstuvwxyz'
letras_maiusculas = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
numeros = '0123456789'
simbolos = '!@#$%^&*()_+-=[]{}|;:,.<>/?'


def gerar_senha(comprimento, lista_de_caracteres,caracteres_garantidos):

    # ---Verifica o Comprimento da lista ---
    if not lista_de_caracteres:
        return "ERRO. A lista de characters esta vazia. Escolha pelo Menos um Tipo"

    if comprimento <len(caracteres_garantidos):
        return f"ERRO: O comprimento ({comprimento}) e Menor que o Numero de tipos obrigatorios ({len(caracteres_garantidos)})."

    caracteres_restantes = comprimento - len(caracteres_garantidos)


    for _ in range(caracteres_restantes):
        caracteres_aleatorio = random.choice(lista_de_caracteres)
        caracteres_garantidos.append(caracteres_aleatorio)

    random.shuffle(caracteres_garantidos)
    senha = "".join(caracteres_garantidos)

    return f"Sua nova senha aleatória é: {senha}"

# --- FLUXO PRINCIPAL DO PROGRAMA ---

#coleta o comprimento e garante um número inteiro.
try:
    comprimento= int(input("Qual o Tamanho da Senha? "))
    if comprimento <= 0:
        raise ValueError
except ValueError:
    print("ERRO o comprimento deve um numero inteiro!!")
    exit()



#-- Construi a lista de caracteres --#


lista_de_caracteres = ""
caracteres_garantidos = []
print("\nQUAIS TIPOS DE CARACTERES A SENHA DEVE TER ? ")

escolha_minusculas = input("Letras Minúsculas (S/N)? ")
if escolha_minusculas.upper() == "S":
    lista_de_caracteres += letras_minusculas
    caracteres_garantidos.append(random.choice(letras_minusculas))

if input("Letras Maiúsculas (S/N)? ").upper() == "S":
    lista_de_caracteres += letras_maiusculas
    caracteres_garantidos.append(random.choice(letras_maiusculas))

if input("Números (S/N)? ") .upper() == "S":
    lista_de_caracteres += numeros
    caracteres_garantidos.append(random.choice(numeros))

if input("Símbolos (S/N)? ").upper() == "S":
    lista_de_caracteres += simbolos
    caracteres_garantidos.append(random.choice(simbolos))


#Executa e imprimi o resultado

minha_nova_senha = gerar_senha(comprimento, lista_de_caracteres,caracteres_garantidos)

print("-" * 30)
print(minha_nova_senha)
print("-" * 30)