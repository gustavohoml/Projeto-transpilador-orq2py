from runtime.servicos import *

idade = 20
nota = 8
if (idade >= 18):
    print('Maior de idade')
    if (nota >= 7):
        print('Aprovado')
    else:
        print('Reprovado')
else:
    print('Menor de idade')
if (nota < 10):
    print('Nota menor que 10')
