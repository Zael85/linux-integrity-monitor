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

1. Clone o repositório e entre na pasta:
   ```bash
   git clone https://github.com/Zael85/linux-integrity-monitor.git
   cd linux-integrity-monitor
   ```

2. Execute o monitor:
   ```bash
   python3 monitor.py
   ```

3. Com o terminal rodando, abra a pasta `./arquivos_criticos` que será criada automaticamente e modifique ou apague o arquivo `config_servidor.conf` para ver o alerta disparando.

## Exemplo de saída no terminal

```text
🛡️ Iniciando Monitor de Integridade (FIM) na pasta: ./arquivos_criticos
[✓] Baseline criado com 1 arquivo(s). Monitorando alterações...

[HIGH] 2026-12-11T18:12:09.851011 | MODIFICADO: ./arquivos_criticos/config_servidor.conf (Hash alterado! Novo SHA256: 64ab9093dbc0fd07...)
```
## Próximos passos
- [ ] Adicionar envio automático de alertas via Webhook (Discord/Slack).
- [ ] Integrar a leitura do security_alerts.json com coletores de logs (como Datadog Agent, Filebeat ou Wazuh).
