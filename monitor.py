import os
import time
import json
import hashlib
from datetime import datetime

PASTA_ALVO = "./arquivos_criticos"
ARQUIVO_LOG = "security_alerts.json"

def calcular_sha256(caminho_arquivo):
    """Gera o hash SHA-256 de um arquivo para verificar sua integridade."""
    sha256 = hashlib.sha256()
    try:
        with open(caminho_arquivo, "rb") as f:
            for bloco in iter(lambda: f.read(4096), b""):
                sha256.update(bloco)
        return sha256.hexdigest()
    except (FileNotFoundError, PermissionError):
        return None

def registrar_alerta(tipo_evento, arquivo, detalhes):
    """Salva o alerta em formato JSON (compatível com SIEM / Datadog) e exibe no terminal."""
    alerta = {
        "timestamp": datetime.now().isoformat(),
        "severity": "HIGH" if tipo_evento in ["MODIFICADO", "DELETADO"] else "MEDIUM",
        "event_type": tipo_evento,
        "file": arquivo,
        "details": detalhes
    }
    print(f"[{alerta['severity']}] {alerta['timestamp']} | {tipo_evento}: {arquivo} ({detalhes})")
    
    with open(ARQUIVO_LOG, "a", encoding="utf-8") as log:
        log.write(json.dumps(alerta, ensure_ascii=False) + "\n")

def mapear_baseline(pasta):
    """Cria o mapa inicial de hashes dos arquivos."""
    baseline = {}
    for raiz, _, arquivos in os.walk(pasta):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            hash_atual = calcular_sha256(caminho)
            if hash_atual:
                baseline[caminho] = hash_atual
    return baseline

def iniciar_monitoramento():
    if not os.path.exists(PASTA_ALVO):
        os.makedirs(PASTA_ALVO)
        with open(os.path.join(PASTA_ALVO, "config_servidor.conf"), "w") as f:
            f.write("PORT=22\nALLOW_ROOT=no\n")

    print(f"🛡️ Iniciando Monitor de Integridade (FIM) na pasta: {PASTA_ALVO}")
    baseline = mapear_baseline(PASTA_ALVO)
    print(f"[✓] Baseline criado com {len(baseline)} arquivo(s). Monitorando alterações...\n")

    try:
        while True:
            time.sleep(3)
            estado_atual = mapear_baseline(PASTA_ALVO)

            # 1. Verifica arquivos modificados ou novos
            for caminho, hash_atual in estado_atual.items():
                if caminho not in baseline:
                    registrar_alerta("CRIADO", caminho, "Novo arquivo detectado no diretório monitorado")
                elif baseline[caminho] != hash_atual:
                    registrar_alerta("MODIFICADO", caminho, f"Hash alterado! Novo SHA256: {hash_atual[:16]}...")

            # 2. Verifica arquivos deletados
            for caminho in baseline:
                if caminho not in estado_atual:
                    registrar_alerta("DELETADO", caminho, "Arquivo crítico removido do sistema")

            baseline = estado_atual
    except KeyboardInterrupt:
        print("\n[!] Monitoramento encerrado pelo operador.")

if __name__ == "__main__":
    iniciar_monitoramento()
