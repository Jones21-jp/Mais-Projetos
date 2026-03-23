'''
Faça um programa que leia o nome
e o QI de várias pessoas, guardando tudo em uma lista. No final mostre:

1. Quantas pessoas foram cadastradas
2. Uma listagem com as pessoas com o maior QI
3. Uma listagem com as pessoas de menor QI
'''
'''
registro = [[],[],[],[]]

while True:
    registro[0].append(input('Nome: '))
    registro[1].append(int(input('QI: ')))
    continuar = input('Deseja continuar[S/N]? ').strip().upper()[0]
    if continuar == 'N':
        print('Até mais!')
        break
    registro[2].append(max(registro[1]))
    if registro[1] > registro[2]:
        registro[2].append(max(registro[1]))
    registro[3].append(min(registro[1]))
    if registro[1] < registro[3]:
        registro[3].append(min(registro[1]))
    print(f'{registro[2]}'
          f'\n{registro[3]}')
    #print(len(registro[0]))
'''

Pessoas = [[],[]]

while True:
    nome = input('Nome[sair para terminar]: ')
    if nome == 'sair':
        break
    Pessoas[0].append(nome)
    Pessoas[1].append(int(input('QI: ')))

print(f'A quantidade de registros {len(Pessoas[0])}')

maiores_qis = sorted(Pessoas[1], reverse=True)
menores_qis = sorted(Pessoas[1])

print(f'Os QIs em ordem decrescente {maiores_qis}')
for i in maiores_qis:
    print(Pessoas[0][Pessoas[1].index(i)])

print(f'Os QIs em ordem crescente {menores_qis}')
for i in menores_qis:
    print(Pessoas[0][Pessoas[1].index(i)])