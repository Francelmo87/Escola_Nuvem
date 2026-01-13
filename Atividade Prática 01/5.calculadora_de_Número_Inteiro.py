'''
Leia quatro valores inteiros A, B, C e D. A seguir, calcule e mostre a diferença do produto de A e B pelo produto de C e D 
segundo a fórmula: DIFERENCA = (A * B - C * D).
Entrada: O arquivo de entrada contém 4 valores inteiros. 
Saída: Imprima a mensagem "DIFERENCA = " com todas as letras maiúsculas.
'''
print('Digite apenas valores inteiros')
A = int(input('Insira o primeiro valor inteiro '))
B = int(input('Insira o segundo valor inteiro '))
C = int(input('Insira o terceiro valor inteiro '))
D = int(input('Insira o quarto valor inteiro '))

total =  (A * B) - (C * D)

minusculo = f'A Diferençado entre o produto de {A} E {B} pelo o produto de {C} e 4{D} é de {total}'

print(minusculo.upper())