from runtime.servicos import *
from runtime.orqlang_runtime import executar_paralelo

a, b = executar_paralelo([
    ('a', lambda args=(10,): consultar_sistema_a(*args)),
    ('b', lambda args=(10,): consultar_sistema_b(*args)),
]).values()
resultado = combinar_resultados(a, b)
print(resultado)
