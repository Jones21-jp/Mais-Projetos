#Crie uma tupla preenchida com os 10 filmes mais assistidos de todos os tempos, e depois mostre:

#1. Apenas os 3 primeiros mais assistidos
#2. Os últimos 2 mais assistidos
#3. A lista em ordem alfabética
#4. Em que posição está “O rei leão”

#Entrada de dados

dez_f_m_a = (
    'Avatar:(2009)',
    'Vingadores Ultimato: (2019)',
    'Avatar: O Caminho da Água: (2022)',
    'Titanic: (1997)',
    'Star Wars: O Despertar da Força: (2015)',
    'Vingadores: Guerra Infinita: (2018)',
    'Divertidamente 2: (2024)',
    'Homem-Aranha: Sem Volta Para Casa: (2021)',
    'Jurassic World: (2015)',
    'O Rei Leão: (2019)'
)

#Retorno dos dados

print('Os três mais assistidos são:')
for i in dez_f_m_a[0:3]:
    print(f' - {i}')
print('--------------------------')
print('Os últimos dois mais assistidos são:')
for p in dez_f_m_a[-2:len(dez_f_m_a)]:
    print(f' - {p}')
print('--------------------------')
print(f'A lista em ordem alfabética são: ')
for u in sorted(dez_f_m_a):
    print(f' - {u}')
print('--------------------------')
index = dez_f_m_a.index('O Rei Leão: (2019)')
print(f' - O rei leão está na {index + 1}° posição')