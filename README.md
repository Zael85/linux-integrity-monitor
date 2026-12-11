# 🛡️ Linux File Integrity Monitor (FIM)

Ferramenta de defesa cibernética desenvolvida em **Python** para monitorar a integridade de arquivos críticos em sistemas Linux em tempo real, utilizando criptografia **SHA-256** e exportação de logs estruturados em **JSON** para integração com ferramentas de observabilidade e SIEM (como **Datadog**).

## 🎯 Objetivo & Contexto de Segurança
Em ambientes corporativos (Blue Team / SOC), invasores costumam alterar arquivos de configuração ou inserir *backdoors* silenciosamente. Este monitor cria uma linha de base (*baseline*) criptográfica e dispara alertas imediatos caso qualquer arquivo sofra modificação não autorizada, criação suspeita ou exclusão.

## ⚙️ Como funciona por dentro
- **Hashing Criptográfico (`SHA-256`):** Cada arquivo gera uma "impressão digital" única. Se uma única letra do arquivo mudar, o hash muda completamente.
- **Monitoramento Contínuo:** Compara o estado atual do diretório com o *baseline* inicial a cada 3 segundos.
- **Logs Estruturados (`JSON`):** Grava os incidentes em `security_alerts.json` com nível de severidade (`HIGH` / `MEDIUM`) e carimbo de data/hora (`ISO 8601`), padrão exigido por plataformas como **Datadog** e **Splunk**.

## 🚀 Como executar na sua máquina

1. Clone o repositório:
   ```bash
   git clone https://github.com/Zael85/linux-integrity-monitor.git
   cd linux-integrity-monitor
   ```

2. Execute o monitor (utiliza apenas bibliotecas nativas do Python 3, sem precisar instalar pacotes externos):
   ```bash
   python3 monitor.py
   ```

3. **Teste na prática:** Com o terminal rodando, abra a pasta `./arquivos_criticos` que será criada automaticamente e altere, crie ou apague um arquivo para ver o alerta de segurança disparando em tempo real.
