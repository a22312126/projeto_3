# 1 prograna 
""" 1 um programa que pergunte ao utilizador o seu primeiro nome e armazene-o
numa variável nome 
2. Pergunte ao utilizador o seu ano de nascimento e armazene-o numa
variável ano_nascimento.
3. Calcule a idade aproximada do utilizador, assumindo o ano atual como 2025. 
Armazene o
resultado numa variável idade.
4. Imprima uma frase única formatada que diga: "Olá, [Nome]! Nasceste em
[AnoNascimento],
por isso tens [Idade] anos."""

nome = input("Insira seu nome: ")
data_nacimento = int(input("insira a sua data de nacemento: "))

print(f"Ola {nome} nacseste em {data_nacimento} é por isso tens 22 anos")


# 2 programa 

""" um programa que:
1. Peça ao utilizador um número inteiro (num1).
2. Peça ao utilizador um segundo número inteiro (num2).
3. Calcule e imprima os seguintes resultados (utilize f-strings para descrever 
cada resultado):"""

loja_1 = int(input("Insira valor da loja_1: "))
loja_2 = int(input("Insira valor da loja_2: "))

soma = (loja_1+loja_2)
print(f" Soma é {soma}")

diferença = (loja_1-loja_2)
print(f"A diferença é {diferença}")

produto = (loja_1*loja_2)
print(f" O produto é {produto}")

# 3 programa 

""" um programa que:
1. Defina uma variável frase com o seguinte texto
(incluindo os espaços no início e fim):
" Aprender Python é FANTÁSTICO! "
2. Imprima a frase original.
3. Imprima a frase sem os espaços em branco no início 
e no fim (método .strip()).
4. Imprima a frase convertida para MAIÚSCULAS (método .upper()).
5. Imprima a frase convertida para minúsculas (método .lower()).
6. Imprima a frase onde a palavra "FANTÁSTICO"
é substituída por "genial" (método .replace())"""

texte = " Aprender python e Fantastico!"
    
print(texte)
print(texte.strip())
print(texte.upper())
print(texte.lower())
print(texte.replace("Fantastico", "Genial"))    

# 4 programa 

"""um programa que:
1. Peça ao utilizador o seu peso em kg (ex: 72.5) e armazene-o como float.
2. Peça ao utilizador a sua altura em metros (ex: 1.78) 
e armazene-a como float.
3. Calcule o Índice de Massa Corporal (IMC) usando a fórmula: 𝐼𝑀𝐶 =
peso
𝑎𝑙𝑡𝑢𝑟𝑎2
4. Imprima o IMC calculado, formatado com exatamente duas casas decimais."""

peso = float(input("Insira seu peso em kg: "))
altura = float(input("Insira sua altura em metros: "))

IMC = (peso/(altura*altura))
print(f"O resultado é {IMC:.2f} ")