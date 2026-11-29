from runtime.servicos import *

quantidade = 3
preco = buscar_preco(10)
total = calcular_total(preco, quantidade)
final = aplicar_desconto(total, 10)
print(preco)
print(total)
print(final)
