from runtime.servicos import *
from runtime.orqlang_runtime import executar_paralelo

preco, estoque, nome = executar_paralelo([
    ('preco', lambda args=(10,): buscar_preco(*args)),
    ('estoque', lambda args=(10,): verificar_estoque(*args)),
    ('nome', lambda args=(1,): buscar_usuario(*args)),
]).values()
print(preco)
print(estoque)
print(nome)
