'''
Crie um programa que calcule o volume de uma caixa retangular. Use as seguintes dimensões:
Comprimento: 12 cm
Largura: 14 cm
Altura: 20 cm 
'''

comprimento = 12
largura = 14
altura = 20

volume = comprimento * largura * altura

print(f'A caixa tem {volume} cm3 o que equivale a {volume:_} litros'.replace('_', '.'))