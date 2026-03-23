#Operações Matemáticas
'''
print('Olá Mundo!')
print(32 + 63)
print(76 - 37)
print(325 * 33)
print(88 / 9)
print(9 ** 9)


#Vairiável Interna

idade = 24
nome = 'João Pedro'

print(idade)
print(nome)

print(f'Seu nome é {nome}, e sua idade é {idade}')


#Variáveis Externas

nome = input('Digite seu nome:')

print(f'Seu nome é {nome}')


#Escreva um programa que leia 2 idades e retorne a soma delas

idade_1 = int(input('Digite primeira idade:'))
idade_2 = int(input('Digite segunda idade:'))

print(f'A soma das idades é {idade_1 + idade_2}')

#Strings

senai = 'Luis Eulálio'

#Fatiamento
print(senai[0])
print(senai[3:9])
print(senai[:7])
print(senai[3:])

#Análise
print(len(senai))
print(senai.count('l'))
print(senai.find('l'))
print(senai.rfind('l'))



#Transformação
print(senai.upper())
print(senai.lower())
print(senai.capitalize())
senai_novo = senai.replace('L','S')



#Condicionais

altura = float(input('Altura: '))

if altura >1.2:
    print(f'Pode andar no brinquedo!')
else:
    print(f'Quem sabe ano que vem!')

altura = float(input('Altura: '))
peso = float(input('Peso: '))

#E - and
#OU - or

if altura > 2 and peso < 200:
    print('Você vai bater a cabeça!')
elif altura < 1.2 and peso <40:
    print('Quem sabe ano que vem!')
else:
    print('Pode andar no brinquedo!')

#Importar bibliotecas

import random
pc = random.randint(1,3)
print(pc)

#for

#1
for i in  range(1, 10):
    print('*')

#2
for i in range(1,101):
    print(i)

#3
for i in  range(10,0, -1):
    print('i')

#4
soma = 0
for i in range(1, 11):
    n = int(input('N: '))
    soma = soma + n

    print(soma)



#while

#1

contador = 0

while contador < 5:
    contador += 1
    print('OI')


#2

contador = 0
resposta = 'S'

while resposta != 'N': # condição de parada
    print(f'O contador é {contador}')
    contador += 1
    resposta = str(input('Quer continuar S/N? ')).strip().upper()[0]

print('Loop concluído')

#while true

#1

while True:
    n = int(input('Digite algo[999 para parar]: '))
    if n == 999:
        break

#2

while True:
    opcao = int(input('1. OI'
                      '\n2. Olá'
                      '\n3. Bem vindo'
                      '\n4. Sair ----> '))

    if opcao == 1:
        print('OI')
    elif opcao == 2:
        print('Olá')
    elif opcao == 3:
        print('Bem vindo')
    elif opcao == 4:
        print('Até logo!')
        break

#type() = retorno do valor da variavel

#Try e Except

try:
    # código que pode gerar uma exceção
    x = 10 / 0

except ZeroDivisionError:
    # código a ser executado caso ocorra uma exceção do tipo ZeroDivisionError

    print("Erro: divisão por zero")

#Funções

def quebralinha():
    print('-*-' * 20)

def mensagem(x):
    quebralinha()
    print(x)
    quebralinha()

def area(x,y):
    A = x * y
    return A

#quebralinha()
#mensagem('Bem vindo ao Senai')
#mensagem('Bem vindo ao Curso de Python')

area_do_terreno = area(8,9)
print(area_do_terreno)

#Tuplas

carro = ('Ferrari', 'Vermelha', 2025)

#Fatiamento

print(carro)
print(carro[0])
print(carro[0:2])
print(carro[-1])

#Interção
for i in carro:
    print(i)

for i in range(0, len(carro)):
    print(carro[i])

for pos, carac in enumerate(carro):
    print(f'{pos} - {carac}')

idades = (8, 9, 50, 21, 32, 66, 77, 100, 2)

print(max(idades))
print(min(idades))
print(sum(idades))
print(len(idades))
print(sum(idades) / len(idades))
print(sorted(idades))
print(sorted(idades, reverse = True))

#Listas

carro = ['Ferrari', 'Vermelha', '2023']

print(carro)
carro[1] = 'Amarelo'
print(carro) #cria no final da lista
carro.append('Gasolina') #cria no final da lista
print(carro)
carro.insert(1, '979CV') #insere na posição 1
print(carro)
carro.pop(-1) #remove o item na posição 1
print(carro)
carro.remove('979CV') #remove o valor '979CV'
len(carro)            # retorna o tamanho da lista
print(carro)

#Operações
a = [1,2,3]
b = [3,2,1]

print(a + b)
print(a * 2)

#Cópia de listas
a = [1,2,3]
b = a[:]

b.append(1)

print(f'{a}\n{b}')


#Listas Aninhadas

Alunos = []
dados = []

for i in range(3):
    dados.append(input('Nome: '))
    dados.append(int(input('Idade: ')))
    Alunos.append(dados[:])
    dados.clear()
    print(Alunos)

lista = [['João', 56],['Maria', 74], ['Thiago', 5]]

print(lista[0][0])

for i in lista:
    print(i[0])

#Colunas

nomes = []
idades = []
sexos = []
Alunos = []

for i in range(3):
    nomes.append(input('Nome: '))
    idades.append(int(input('Idade: ')))
    sexos.append(input('Sexo[M/F]: ').strip().upper()[0])

Alunos.append(nomes)
Alunos.append(idades)
Alunos.append(sexos)
print(nomes)
print(idades)
print(sexos)

print(f'A lista final é{Alunos}')


Alunos = [[],[],[]]

for i in range(3):
    Alunos[0].append(input('Nome: '))
    Alunos[1].append(int(input('Idade: ')))
    Alunos[2].append(input('Sexo[M/F]: ').strip().upper()[0])
    print(Alunos)

print(f'A lista final é {Alunos}'
      f'\ne o Aluno mais velho é o/a {Alunos[0][Alunos[1].index(max(Alunos[1]))]}')
'''

#Dicionários

df = {'Nome':'João Pedro', 'Idade': 24}

print(df['Nome'])

df['Sexo'] = 'M'
#del df[('Idade')]       #Para deletar informações
print(df)
print(df.values())
print(df.keys)
print(df.items)

#1

df = [{'Marca': 'A', 'Modelo': 'X', 'Ano': 2000},
      {'Marca': 'B', 'Modelo': 'Y', 'Ano': 2001},
      {'Marca': 'C', 'Modelo': 'Z', 'Ano': 2002}]
#print(df[1]['Marca'])
carro = {}
df = []
for i in range(3):
    carro['Marca'] = input('Marca: ')           #Para adicionar informações atraves de input's ou de outras listas, dicionários, etc
    carro['Modelo'] = input('Modelo: ')
    carro['Ano'] = int(input('Ano: '))
    df.append(carro.copy())
print(df)

#2

df = { 'Marca' : ['A', 'B', 'C'],
       'Modelo': ['X', 'Y', 'Z'],
       'Ano'   : [2000, 2001, 2002]}
#print(df['Modelo'[1]])

Marca = []
Modelo = []
Ano = []
df = {}
for i in range(3):
    Marca.append(input('Marca: '))
    Modelo.append(input('Modelo: '))
    Ano.append(int(input('Ano: ')))

df['Marca'] = Marca[:]
df['Modelo'] = Modelo[:]
df['Ano'] = Ano[:]
print(df)