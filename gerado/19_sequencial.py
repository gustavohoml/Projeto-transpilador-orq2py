from runtime.servicos import *
from runtime.orqlang_runtime import executar_paralelo

a = consultar_sistema_a(10)
b = consultar_sistema_b(10)
resultado = combinar_resultados(a, b)
print(resultado)
