from runtime.servicos import *
from runtime.orqlang_runtime import executar_paralelo

x = 10
if (x > 5):
    preco, estoque = executar_paralelo([
        ('preco', lambda args=(10,): buscar_preco(*args)),
        ('estoque', lambda args=(10,): verificar_estoque(*args)),
    ]).values()
    print(preco)
    print(estoque)
else:
    print('Condicao falsa')
