'''
Crie um programa que leia o nome, sexo e idade de vários Alunos, guardando os dados de cada aluno em um dicionário e todos os dicionários em uma lista. No final mostre:

1. Quantas pessoas foram cadastradas
2. A média de idade do grupo
3. Uma lista com todas as mulheres
4. Uma lista com todas as pessoas com idade acima da média
'''

alunos = []

while True:
    nome = input('Nome[fim para parar]: ')
    if nome == 'fim':
        break
    sexo = input('Sexo[M/F]: ')
    idade = int(input('Idade: '))

    alunos.append({'nome': nome, 'sexo': sexo, 'idade': idade})

#Quantas pessoas foram cadastradas
num_cadastrados = len(alunos)

#A média de idade do grupo
soma_idades = sum(aluno['idade'] for aluno in alunos)
media_idades = soma_idades/num_cadastrados

#Uma lista com todas as mulheres
mulheres = [aluno['nome'] for aluno in alunos if aluno['sexo'] == 'F']

#Uma lista com todas as pessoas com idade acima da média
acima_media = [aluno['nome'] for aluno in alunos if aluno['idade'] > media_idades]

print(f'Número de pessoas cadastradas: {num_cadastrados}'
      f'\nIdade média do grupo: {media_idades}'
      f'\nLista das mulheres do grupo = {mulheres}'
      f'\nLista de pessoas com idades acima da média: {acima_media}')
