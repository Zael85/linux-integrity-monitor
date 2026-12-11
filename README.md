# 🛡️ Linux File Integrity Monitor (FIM)

Script desenvolvido em **Python** para vigiar arquivos críticos no Linux e detectar alterações não autorizadas em tempo real usando criptografia **SHA-256**.

## Objetivo
Criei este projeto para colocar em prática conceitos de defesa cibernética e observabilidade. A ideia é simular o monitoramento de arquivos sensíveis de um servidor Linux: se alguém alterar, criar ou apagar um arquivo dentro da pasta protegida, o script identifica a mudança na hora e registra o evento em formato **JSON** (padrão que estou estudando para enviar logs ao **Datadog e a outros sistemas de trabalho na rede**).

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

## Próximos passos
- [ ] Adicionar envio automático de alertas via Webhook (Discord/Slack).
- [ ] Conectar a leitura do `security_alerts.json` diretamente com um agente do Datadog.

## Exemplo de saída no terminal

```text
🛡️ Iniciando Monitor de Integridade (FIM) na pasta: ./arquivos_criticos
[✓] Baseline criado com 1 arquivo(s). Monitorando alterações...

[HIGH] 2026-12-11T18:12:09.851011 | MODIFICADO: ./arquivos_criticos\config_servidor.conf (Hash alterado! Novo SHA256: 64ab9093dbc0fd07...)
```
