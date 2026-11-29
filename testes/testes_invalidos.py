import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

testes = {
    "sem_fim": "INICIO VAR x = 10",
    "sem_entao": "INICIO SE x > 5 IMPRIMIR x FIM FIM",
    "parentese_aberto": "INICIO SERVICO teste(10 FIM",
    "sem_operando": "INICIO VAR x = 10 + FIM",
    "caractere_ilegal": "INICIO VAR x = 10 @ FIM",
    "comparacao_encadeada": "INICIO IMPRIMIR 1 < x < 10 FIM",
    "sem_vezes": "INICIO REPITA 3 IMPRIMIR 1 FIM FIM",
}

aprovados = 0

with TemporaryDirectory() as pasta:
    for nome, codigo in testes.items():
        entrada = Path(pasta) / f"{nome}.orq"
        saida = Path(pasta) / f"{nome}.py"

        entrada.write_text(codigo, encoding="utf-8")

        resultado = subprocess.run(
            [
                sys.executable,
                "-m",
                "transpilador.main",
                str(entrada),
                str(saida)
            ],
            capture_output=True,
            text=True
        )

        passou = (
            resultado.returncode == 1
            and "ERRO:" in resultado.stderr
            and not saida.exists()
        )

        if passou:
            aprovados += 1
            print(f"[APROVADO] {nome}")
        else:
            print(f"[REPROVADO] {nome}")

        print(resultado.stderr.strip())

print(f"\nRESULTADO: {aprovados}/{len(testes)}")
sys.exit(0 if aprovados == len(testes) else 1)