#Crie um programa que leia o nome completo de uma pessoa e mostre:
#1. O nome com todas as letras maiúsculas
#2. O nome com todas minúsculas
#3. Quantas letras ao todo (sem considerar os espaços)
#4. Quantas letras tem o primeiro nome

#Entrada dos dados

nome = input('Digite seu nome: ').strip()

#Manipulação dos dados

quant_letras_sem_espaço = len(nome) - nome.count(' ')
posicao_1_espaco = nome.find(' ')
primeiro_nome = nome[0:posicao_1_espaco]
letras_1_nome = len(primeiro_nome)

#Retorno dos dados

print(f'Maiúsculas: {nome.upper()}\n'
      f'Minúsculas: {nome.lower()}\n'
      f'Quantidade de letras do nome {quant_letras_sem_espaço}\n'
      f'Quantidade de letras no primeiro nome {letras_1_nome}')
      