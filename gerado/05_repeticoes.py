from runtime.servicos import *

n = 3
contador = 0
for _ in range(n):
    n = (n + 1)
    for _ in range(2):
        contador = (contador + 1)
print(contador)
print(n)
