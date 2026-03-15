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

""""""