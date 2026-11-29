from runtime.servicos import *
from runtime.orqlang_runtime import executar_paralelo

i = 1
for _ in range(3):
    ok = registrar_log('Execucao')
    print(i)
    i = (i + 1)
