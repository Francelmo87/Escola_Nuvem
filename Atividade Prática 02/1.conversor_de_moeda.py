''' 
Crie um programa que converte um valor em reais para dólares e euros. Use os seguintes dados:

Valor em reais: R$ 100.00
Taxa do dólar: R$ 5.60
Taxa do euro: R$ 6.60 

O programa deve calcular e exibir os valores convertidos, arredondando para duas casas decimais.
'''


valor = float(input('Insira um valor que converterei para Dólar e Euro: '))

dolar = valor * 5.60
euro = valor * 6.60

print(f'o valor digitado em reais R$ {valor}')
print(f'o valor digitado em Dólar R$ {round(dolar, 2)}')
print(f'o valor digitado em Euros R$ {round(euro, 2)}')