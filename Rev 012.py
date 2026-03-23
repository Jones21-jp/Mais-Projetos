#Escreva um programa que leia o peso de 7 pessoas,
#e no final, mostre qual foi o maior e o menor peso lidos

#Entrada de dados

maior_peso = None
menor_peso = None

for i in range(7):
    peso = float(input('Digite seu peso: '))
    if maior_peso == None and menor_peso == None:
        maior_peso = peso
        menor_peso = peso

    if peso > maior_peso:
        maior_peso = peso

    if peso < menor_peso:
        menor_peso = peso

#Retorno dos dados

print(f'O maior peso é {maior_peso}kg'
      f'\ne menor peso é {menor_peso}kg')