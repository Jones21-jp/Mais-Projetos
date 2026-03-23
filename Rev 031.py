#Escreva um programa que crie um dicionário com as informações de 5 livros,
#como título, autor, ano de lançamento e número de páginas.
#Em seguida, exiba apenas os autores dos livros.

dl = {'Título'           : [],
      'Autor'            : [],
      'Ano de Lançamento': [],
      'Número de páginas': []}

info = [[],[],[],[]]
for i in range(5):
      info[0].append(input('Título: '))
      info[1].append(input('Autor: '))
      info[2].append(input('Ano de Lançamento: '))
      info[3].append(input('N° de páginas: '))
dl['Título'] = info[0][:]
dl['Autor'] = info[1][:]
dl['Ano de Lançamento'] = info[2][:]
dl['Número de páginas'] = info[3][:]
print(dl)
for i in dl['Autor']:
      print(f'- {i}')