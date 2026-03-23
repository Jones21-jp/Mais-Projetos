#Escreva um programa que tenha uma função, maior(),
#que receba 5 parâmetros e retorne qual é o maior deles

#Entrada de dados
try:
    def maior(a, b, c, d, e):
        M = a
        if b > M:
            M = b
        if c > M:
            M = c
        if d > M:
            M = d
        if e > M:
            M = e
        return M

    p1 = int(input('Número: '))
    p2 = int(input('Número: '))
    p3 = int(input('Número: '))
    p4 = int(input('Número: '))
    p5 = int(input('Número: '))
    print(maior(p1, p2, p3, p4, p5))
except ValueError:
    print('Erro: valor não suportado')