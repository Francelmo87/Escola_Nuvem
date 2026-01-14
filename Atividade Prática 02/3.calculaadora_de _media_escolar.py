'''Crie um programa que calcula a média escolar de um aluno. Use as seguintes notas:

Nota 1: 7.5
Nota 2: 8.0
Nota 3: 6.5 

O programa deve calcular a média e exibir todas as notas e o resultado final, arredondando para duas casas decimais.
'''


nota_1 = 7.5
nota_2 = 8.0
nota_3 = 6.5 

media = (nota_1 + nota_2 + nota_3)/3

print(f'as notas do aluno foram: nota 1 foi {float(nota_1):.2f}, a nota 2 foi {float(nota_2):.2f} e a nota 3 foi de {float(nota_3):.2f}, desta feita o valor da média é {round(media, 2 )}')

# Extra
if media >= 7:
    print('Aluno aprovado por média')
else:
    print('Aluno reprovado')

