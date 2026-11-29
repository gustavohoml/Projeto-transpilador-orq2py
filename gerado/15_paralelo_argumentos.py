from runtime.servicos import *
from runtime.orqlang_runtime import executar_paralelo

a = 10
b = 20
a, b = executar_paralelo([
    ('a', lambda args=(b, 2,): calcular_total(*args)),
    ('b', lambda args=(a, 3,): calcular_total(*args)),
]).values()
print(a)
print(b)
