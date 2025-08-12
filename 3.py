"""
Faça um Programa que leia 4 notas, mostre as notas e a média na tela"""

notas = []
soma = media = 0
for i in range(4):
    nota = float(input(f'Digite a {i+1}ª nota => '))
    notas.append(nota)

#soma = soma + nota
    soma += nota
    media = soma/4
for i in range(4):
    print(f'{i+1}º Nota foi {notas[i]:.0f}')
    print(f'A média foi : {media:.0f}')    