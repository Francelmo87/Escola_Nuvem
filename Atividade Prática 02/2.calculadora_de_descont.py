'''
Desenvolva um programa que calcula o desconto em uma loja. Use as seguintes informações:

Nome do produto: "Camiseta"
Preço original: R$ 50.00
Porcentagem de desconto: 20%
 
O programa deve calcular o valor do desconto e o preço final, exibindo todos os detalhes.
'''


produto = 'Camiseta'
preco_original = 50.00
desconto = preco_original - (preco_original * 0.2)

print(f' A {produto} cujo preço original é de R$ {float(preco_original):.2f} com o desconto passa a ser R$ {float(desconto):.2f}')