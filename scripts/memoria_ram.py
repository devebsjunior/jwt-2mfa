import os
from datetime import datetime
import psutil

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.path.join(BASE_DIR, "logs")

os.makedirs(LOG_DIR, exist_ok=True)

ARQUIVO = os.path.join(
    LOG_DIR,
    "resposta_monitor_memoria.txt"
)

mem = psutil.virtual_memory()

texto = f"""
========================================
MONITORAMENTO DE MEMÓRIA
========================================
Data/Hora: {datetime.now()}

Total: {mem.total / (1024**3):.2f} GB
Utilizada: {mem.used / (1024**3):.2f} GB
Livre: {mem.available / (1024**3):.2f} GB
Percentual: {mem.percent} %

========================================
PROCESSOS COM MAIOR CONSUMO DE MEMÓRIA
========================================

"""

processos = []

for proc in psutil.process_iter(
    ['pid', 'name', 'memory_info']
):
    try:
        memoria_mb = proc.info['memory_info'].rss / (1024 * 1024)

        processos.append({
            'pid': proc.info['pid'],
            'nome': proc.info['name'],
            'memoria': memoria_mb
        })

    except (
        psutil.NoSuchProcess,
        psutil.AccessDenied,
        psutil.ZombieProcess
    ):
        pass

processos = sorted(
    processos,
    key=lambda p: p['memoria'],
    reverse=True
)

for proc in processos[:20]:

    texto += (
        f"PID: {proc['pid']:<8} "
        f"MEM: {proc['memoria']:>8.2f} MB   "
        f"PROGRAMA: {proc['nome']}\n"
    )

texto += "\n========================================\n"

with open(ARQUIVO, "a", encoding="utf-8") as f:
    f.write(texto)

print(texto)