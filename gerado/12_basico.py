from runtime.servicos import *
from runtime.orqlang_runtime import executar_paralelo

usuario = 1
nome = buscar_usuario(usuario)
print(nome)
