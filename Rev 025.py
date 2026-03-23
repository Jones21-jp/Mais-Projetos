#Usando tuplas, leia um número de 0 a 15,
#e retorne esse número escrito por extenso
from operator import index

#Entrada e retorno de dados

lista_ns = ('Zero',
            'Um',
            'Dois',
            'Três',
            'Quatro',
            'Cinco',
            'Seis',
            'Sete',
            'Oito',
            'Nove',
            'Dez',
            'Onze',
            'Doze',
            'Treze',
            'Quatorze',
            'Quinze'
            )
try:
    n = int(input('Número: '))
    while n < 0 or n > 15:
        n = int(input('Número: '))
    #Retorno dos dados
    print(f'Seu número por extenso é = {lista_ns[n]}')
except ValueError:
    print('Erro: Digite apenas números!')