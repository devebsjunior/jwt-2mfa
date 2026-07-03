# monitor_cpu.py

import os
from datetime import datetime
import psutil

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LOG_DIR = os.path.join(BASE_DIR, "logs")
ARQUIVO_LOG = os.path.join(LOG_DIR, "resposta_monitor_cpu.txt")

os.makedirs(LOG_DIR, exist_ok=True)

agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

cpu_percentual = psutil.cpu_percent(interval=1)
cpu_fisicas = psutil.cpu_count(logical=False)
cpu_logicas = psutil.cpu_count(logical=True)
frequencia = psutil.cpu_freq()

texto = f"""
=========================================
MONITORAMENTO DE CPU
=========================================
Data/Hora: {agora}

Uso da CPU: {cpu_percentual} %

Núcleos Físicos: {cpu_fisicas}
Núcleos Lógicos: {cpu_logicas}

Frequência Atual: {frequencia.current:.2f} MHz
Frequência Máxima: {frequencia.max:.2f} MHz
Frequência Mínima: {frequencia.min:.2f} MHz

=========================================

"""

with open(ARQUIVO_LOG, "a", encoding="utf-8") as arquivo:
    arquivo.write(texto)

print("Monitoramento gravado em:")
print(ARQUIVO_LOG)
