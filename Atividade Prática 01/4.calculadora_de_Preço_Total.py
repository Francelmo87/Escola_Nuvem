'''
Desenvolva um programa que calcule o preço total de uma compra. Use as seguintes informações:
Nome do produto: "Cadeira Infantil"
Preço unitário: R$ 12.40
Quantidade: 3 
O programa deve calcular o preço total e exibir todas as informações, incluindo o resultado final.
'''

nome_produto = 'Cadeira infatil'
preco_unitario = 12.40
quantidade = 3

total = preco_unitario * quantidade

print('='*100)
print(f'''
      A {nome_produto} cujo preço unitário é de R$ {float(preco_unitario):.2f}
      e a quantidade adquirida é de {quantidade} unidade,
      portanto o total é de R$ {float(total):.2f}
      ''')
print('='*100)


