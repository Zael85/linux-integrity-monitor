# 🛡️ Linux File Integrity Monitor (FIM)

Script desenvolvido em **Python** para vigiar arquivos críticos no Linux e detectar alterações não autorizadas em tempo real usando criptografia **SHA-256**.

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
