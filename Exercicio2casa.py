# 1 programa 
"""um programa que peça ao utilizador a sua idade
e classifique a etapa de vida de acordo com
as seguintes regras:
• Menor que 13 anos: "Criança"
• Entre 13 e 19 anos (inclusive): "Adolescente"
• Entre 20 e 64 anos (inclusive): "Adulto"
• Igual ou superior a 65 anos: "Idoso"""

idade = int(input("Quantos anos tens? "))

if idade < 13:
    print("Criança")
    
elif idade >= 13 and idade <= 19:
    print("Adolecente")
    
elif idade >= 20 and idade <= 64:
    print("Adulto")
    
else:
    print("Idoso")        


# 2 Programa 

"""  um programa que analise temperaturas diárias. O programa deve:
• Criar uma lista vazia chamada temperaturas.
• Utilizar um ciclo for com range() para pedir ao utilizador 5 valores de
    temperatura.
• Adicionar cada valor inserido à lista.
• No final, calcular e imprimir a média das temperaturas inseridas."""

temperaturas = []

for i in range(5):
    while True:
        try:
            temp = float(input(f"Temperatura{i+1}: "))
            temperaturas.append(temp)
            break
        except ValueError:
            print("Valor invalido! Insira novamente")
            
media = sum(temperaturas) / len(temperaturas)
            
print("Temperaturas registradas", temperaturas)
print(f"A temperatura meida é {media:.1f} graus.")

# 3 programa

""" um programa que simule um jogo de adivinhação simples.
1. Defina uma variável numero_secreto = 11 (pode escolher 
outro número inteiro).
2. Crie um ciclo while que peça ao utilizador para tentar adivinhar o número.
3. O ciclo deve continuar a pedir tentativas até que o utilizador 
acerte no número secreto.
4. Se o utilizador acertar, imprima "Parabéns! Acertou.
" e o programa deve terminar.
5. Se o utilizador falhar, imprima "Tente novamente.".
O programa só deve terminar quando o utilizador acertar no número"""

numero_secreto = 11
entrada = 0

while entrada != numero_secreto:
    entrada = int(input(f"Advinha o numero secreto: "))
    if entrada == numero_secreto:
        print("Parabens acertou")
        
    else:
        print("Tente novamente")