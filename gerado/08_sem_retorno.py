from runtime.servicos import *
from runtime.orqlang_runtime import executar_paralelo

registrar_log('Inicio')
nome = buscar_usuario(1)
print(nome)
