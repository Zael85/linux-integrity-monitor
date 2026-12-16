# 🛡️ Linux File Integrity Monitor (FIM)

Script desenvolvido em **Python** para vigiar arquivos críticos no Linux e detectar alterações não autorizadas em tempo real usando criptografia **SHA-256**.
<details>
<summary>🇺🇸 <b>English Version (Click to expand)</b></summary>

<br>

**Goal:** Develop an agnostic Linux file integrity monitoring solution to apply cyber defense and observability concepts.  
**How it works:** Real-time detection. Monitors sensitive directories to identify file creations, modifications, or deletions.  
**Universal Compatibility (JSON):** Generates industry-standard structured logs, ready to be ingested by any analysis, SIEM, or observability tool (such as Datadog, Elastic, Splunk, or Wazuh).

## How it works
- **SHA-256 Baseline:** On startup, the script calculates the hash of each file in the monitored folder to establish a secure reference.
- **Continuous Verification:** Every 3 seconds, it compares current hashes against the initial baseline.
- **Incident Logging:** Any modification triggers a terminal alert and saves the details to `security_alerts.json`.

## How to test

### 🧪 Quick Test Scenario (Try it yourself)

Want to see the monitor in action in under a minute? Follow this simple challenge:

1. **Start the monitor** with `python3 monitor.py` (it will automatically create `./arquivos_criticos/config_servidor.conf` with its initial SHA-256 hash).
2. **Modify a single line** inside `config_servidor.conf` (e.g., change `ALLOW_ROOT=no` to `ALLOW_ROOT=yes`).
3. **Wait 3 seconds** and open the generated **`security_alerts.json`** file.

> **Challenge:** Can you identify from `security_alerts.json` which file was altered and see how its SHA-256 hash changed?

### Option 1: Quick test in the browser (GitHub Codespaces)
1. At the top of this repository, click the green **`<> Code`** button > **`Codespaces`** tab > **`Create codespace on main`**.
2. Once the terminal loads at the bottom, run the monitor:
   ```bash
   python3 monitor.py
   ```
3. The script will automatically create the `./arquivos_criticos` folder with `config_servidor.conf` and record the SHA-256 *baseline*.
4. In the left sidebar, open `arquivos_criticos/config_servidor.conf` and change any value (for example, change `ALLOW_ROOT=no` to `ALLOW_ROOT=yes`).
5. **Result:** Within 3 seconds, the terminal will trigger a `[HIGH] MODIFICADO` alert and create the `security_alerts.json` file with the structured incident log.
6. To stop monitoring, click in the terminal and press **`Ctrl + C`**.

### Option 2: Directly in a Linux terminal
1. Clone the repository and enter the folder:
   ```bash
   git clone https://github.com
   cd linux-integrity-monitor
   ```
2. Run the monitor (`python3 monitor.py`) and modify or delete `./arquivos_criticos/config_servidor.conf` to see the alert trigger.

## Terminal Output Example

```text
🛡️ Iniciando Monitor de Integridade (FIM) na pasta: ./arquivos_criticos
[✓] Baseline criado com 1 arquivo(s). Monitorando alterações...

[HIGH] 2026-12-11T18:12:09.851011 | MODIFICADO: ./arquivos_criticos/config_servidor.conf (Hash alterado! Novo SHA256: 64ab9093dbc0fd07...)
```

## Next Steps
- [ ] Add automated alert notifications via Webhook (Discord/Slack).
- [ ] Integrate `security_alerts.json` ingestion with log collectors.

---

</details>


## Objetivo
Desenvolver uma solução agnóstica de monitoramento de arquivos em Linux para aplicar conceitos de defesa cibernética e observabilidade.
Como funciona na prática:
• Detecção em tempo real: Monitora diretórios sensíveis para identificar criações, alterações ou exclusões de arquivos.
• Compatibilidade universal (JSON): Gera logs estruturados em formato padrão de mercado, prontos para serem ingeridos por qualquer ferramenta de análise, SIEM ou observabilidade (como Datadog, Elastic, Splunk ou Wazuh).
## Funcionamento
- **Baseline com SHA-256:** Ao iniciar, o script calcula o hash de cada arquivo da pasta monitorada para ter uma referência segura.
- **Verificação contínua:** A cada 3 segundos, compara os hashes atuais com o baseline inicial.
- **Registro de incidentes:** Qualquer alteração gera um alerta no terminal e salva os detalhes no arquivo `security_alerts.json`.

## Como testar
### 🧪 Cenário de Teste Rápido (Teste você mesmo)

Quer ver o monitor funcionando em menos de um minuto? Siga este desafio simples:

1. **Inicie o monitoramento** com `python3 monitor.py` (ele criará automaticamente `./arquivos_criticos/config_servidor.conf` com o hash SHA-256 inicial).
2. **Altere uma única linha** dentro de `config_servidor.conf` (ex.: mude `ALLOW_ROOT=no` para `ALLOW_ROOT=yes`).
3. **Aguarde 3 segundos** e abra o arquivo **`security_alerts.json`** que será gerado na pasta.

> **Desafio:** Você consegue identificar pelo `security_alerts.json` qual arquivo foi alterado e ver como o hash SHA-256 dele mudou?

### Opção 1: Teste rápido pelo navegador (GitHub Codespaces)
1. No topo deste repositório, clique no botão verde **`<> Code`** > aba **`Codespaces`** > **`Create codespace on main`**.
2. Quando o terminal carregar na parte inferior, execute o monitor:
   ```bash
   python3 monitor.py
   ```
3. O script criará automaticamente a pasta `./arquivos_criticos` com o arquivo `config_servidor.conf` e registrará o *baseline* SHA-256.
4. No menu lateral esquerdo, abra `arquivos_criticos/config_servidor.conf` e altere qualquer valor (por exemplo, mude `ALLOW_ROOT=no` para `ALLOW_ROOT=yes`).
5. **Resultado:** Em até 3 segundos, o terminal disparará um alerta `[HIGH] MODIFICADO` e criará o arquivo `security_alerts.json` com o log estruturado do incidente.
6. Para encerrar o monitoramento, clique no terminal e pressione **`Ctrl + C`**.

### Opção 2: Direto no terminal Linux
1. Clone o repositório e entre na pasta:
   ```bash
   git clone https://github.com/Zael85/linux-integrity-monitor.git
   cd linux-integrity-monitor
   ```
2. Execute o monitor (`python3 monitor.py`) e modifique ou apague o arquivo `./arquivos_criticos/config_servidor.conf` para ver o alerta disparando.

## Exemplo de saída no terminal

```text
🛡️ Iniciando Monitor de Integridade (FIM) na pasta: ./arquivos_criticos
[✓] Baseline criado com 1 arquivo(s). Monitorando alterações...

[HIGH] 2026-12-11T18:12:09.851011 | MODIFICADO: ./arquivos_criticos/config_servidor.conf (Hash alterado! Novo SHA256: 64ab9093dbc0fd07...)
```
## Próximos passos
- [ ] Adicionar envio automático de alertas via Webhook (Discord/Slack).
- [ ] Integrar a leitura do security_alerts.json com coletores de logs).
