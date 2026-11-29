from runtime.servicos import *
from runtime.orqlang_runtime import executar_paralelo

sensor = 102
temperatura = ler_temperatura(sensor)
alta = verificar_limite(temperatura, 60)
if alta:
    ok = gerar_alerta('Temperatura alta')
else:
    print('Temperatura normal')
