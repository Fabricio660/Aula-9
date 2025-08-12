"""
Faça um Programa que leia um vetor de 10 caracteres, e diga quantas consoantes foram lidas. Imprima as consoantes"""

caracteres = []
for i in range(10):
    c = input(f'Digite o {i+1}º caractere: ').lower()

    if len(c) == 1:
        caracteres.append(c)
    else:
        print('Digite apenas 1 caractere!')
        exit()

        #Lista de Vogais
Vogais = ['a','e','i','o','u']


consoantes = [c for c in caracteres if c.isalpha() and c not in Vogais]

print(f'Quantidade de consoantes:{len(consoantes)}')
print('Consoantes lidas',*consoantes)
         