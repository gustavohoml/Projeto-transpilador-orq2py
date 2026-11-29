from runtime.servicos import *
from runtime.orqlang_runtime import executar_paralelo

x = 1
for _ in range(3):
    a, b = executar_paralelo([
        ('a', lambda args=(x, 10,): calcular_total(*args)),
        ('b', lambda args=(x, 20,): calcular_total(*args)),
    ]).values()
    print((a + b))
    x = (x + 1)
