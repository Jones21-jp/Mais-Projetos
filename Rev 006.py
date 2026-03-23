#Crie um programa que leia uma frase e mostre:
#1. Quantas vezes aparece a letra “a”
#2. Em que posição ela aparece a primeira vez
#3. Em que posição ela aparece na última vez

#Entrada de dados

frase = input('Digite uma frase:').strip().lower()

#Manipulação dos dados

frase = frase.replace('á', 'a')
frase = frase.replace('à', 'a')
frase = frase.replace('â', 'a')
frase = frase.replace('ã', 'a')
frase = frase.replace('A', 'a')

#Retorno dos dados

print(f'Quantos As: {frase.count("a")}\n'
      f'Primeiro A: {frase.find('a') + 1}\n'
      f'Ultimo A: {frase.rfind('a') + 1}')