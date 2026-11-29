from runtime.servicos import *
from runtime.orqlang_runtime import executar_paralelo

valores = carregar_valores('a')
media = calcular_media(valores)
print(media)
