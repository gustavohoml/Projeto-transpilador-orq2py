from runtime.servicos import *
from runtime.orqlang_runtime import executar_paralelo

x = 10
total, desconto = executar_paralelo([
    ('total', lambda args=((x + 5), (2 * 3),): calcular_total(*args)),
    ('desconto', lambda args=((x * 10), 20,): aplicar_desconto(*args)),
]).values()
print(total)
print(desconto)
