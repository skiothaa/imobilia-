# Imobilia+

![Banner Imobilia+](banner-imobilia-plus.png)

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white) ![Telegram](https://img.shields.io/badge/Telegram-Bot%20API-26A5E4?logo=telegram&logoColor=white) ![JSON](https://img.shields.io/badge/Persistência-JSON-555555) ![Projeto](https://img.shields.io/badge/Projeto-N2-00897B)

**Imobilia+** é um chatbot de pré-atendimento imobiliário desenvolvido em **Python** com integração à **API do Telegram**.  
O projeto foi criado para a atividade **N2**, com foco em automatizar o atendimento inicial de uma imobiliária por meio de perguntas e opções interativas.

---

## 📌 Objetivo do projeto

O objetivo da Imobilia+ é **facilitar o primeiro contato entre cliente e imobiliária**, coletando informações importantes de forma organizada e automatizada.

Com o bot, o usuário pode:

- registrar preferências de imóveis para **compra**;
- registrar preferências de imóveis para **aluguel**;
- **anunciar** um imóvel;
- **solicitar visita** a um imóvel;
- obter um **protocolo local de atendimento**.

---

## ✅ Requisitos atendidos da atividade

O projeto atende aos critérios do enunciado:

- **Linguagem obrigatória:** Python;
- **Base de desenvolvimento:** Telegram;
- **Chatbot com perguntas e opções de escolha:** sim;
- **Fluxos de compra e aluguel com 33 etapas:** sim;
- **Código-fonte entregue:** sim;
- **Relatório do desenvolvimento:** sim.

### Quantidade de etapas

Cada etapa corresponde a uma pergunta com resposta do usuário, incluindo a escolha inicial do serviço e a confirmação final.

| Fluxo | Perguntas específicas | Total de etapas |
|---|---:|---:|
| Compra | 31 | 33 |
| Aluguel | 31 | 33 |
| Anúncio | 10 | 12 |
| Solicitação de visita | 6 | 8 |

Os fluxos de compra e aluguel superam o mínimo de 30 etapas exigido. Após a confirmação, o bot gera um protocolo local.

---

## 🧠 Funcionalidades do chatbot

### 1. Buscar imóvel para compra
O usuário responde perguntas sobre:
- tipo do imóvel;
- cidade e bairro;
- finalidade;
- orçamento;
- prazo;
- área;
- quantidade de quartos e banheiros;
- garagem;
- imóvel mobiliado;
- acessibilidade;
- pets;
- lazer;
- segurança;
- documentação;
- interesse em visita;
- observações finais.

### 2. Buscar imóvel para aluguel
Segue estrutura semelhante ao fluxo de compra, com adaptação da modalidade de pagamento/garantia locatícia.

### 3. Anunciar imóvel
Permite registrar um imóvel para venda ou aluguel, coletando:
- tipo do imóvel;
- cidade;
- bairro;
- valor pretendido;
- área;
- estado do imóvel;
- disponibilidade;
- período de atendimento;
- observações.

### 4. Solicitar visita
O usuário informa:
- referência do imóvel;
- cidade;
- dia desejado;
- período;
- modalidade da visita;
- observações adicionais.

### 5. Armazenamento local
As solicitações são gravadas em **JSON** no arquivo `atendimentos.json`, permitindo manter um histórico local do atendimento.

### 6. Geração de protocolo
Ao finalizar e confirmar o atendimento, o sistema gera um protocolo no formato:

```text
IMB-XXXXXXXXXXXX
```

---

## 🛠️ Tecnologias utilizadas

- **Python 3**
- **Requests**
- **Telegram Bot API**
- **JSON** para persistência dos dados
- **unittest** para testes automatizados

---

## 🧱 Estrutura do projeto

```text
ImobiliaMais/
├── banner-imobilia-plus.png
├── imobilia.py
├── README.md
├── README.txt
├── Relatorio_ImobiliaMais.docx
├── requirements.txt
└── test_imobilia.py
```

### Arquivos principais

- **imobilia.py** → código-fonte principal do chatbot;
- **test_imobilia.py** → testes automatizados do projeto;
- **requirements.txt** → dependências necessárias;
- **Relatorio_ImobiliaMais.docx** → relatório solicitado pela atividade;
- **README.md** → documentação principal do projeto.

---

## ▶️ Como executar o projeto

### 1. Criar o bot no Telegram
Abra o Telegram e converse com o **@BotFather**.

Envie o comando:

```text
/newbot
```

Depois:
- informe o nome do bot: **Imobilia+**;
- escolha um username disponível, por exemplo: `ImobiliaMaisBot`.

O BotFather fornecerá um **token de acesso**.

> **Importante:** não compartilhe o token com outras pessoas.

---

### 2. Clonar ou extrair o projeto
Caso esteja usando o arquivo `.zip`, basta extraí-lo normalmente.

Depois, abra o terminal dentro da pasta do projeto.

---

### 3. Criar ambiente virtual

#### Linux / Bash / Zsh

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

#### Linux / Fish

```fish
python -m venv .venv
source .venv/bin/activate.fish
pip install -r requirements.txt
```

#### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

---

### 4. Configurar a variável de ambiente do token

#### Linux / Bash / Zsh

```bash
export TELEGRAM_BOT_TOKEN="SEU_TOKEN_AQUI"
```

#### Linux / Fish

```fish
set -gx TELEGRAM_BOT_TOKEN "SEU_TOKEN_AQUI"
```

#### Windows PowerShell

```powershell
$env:TELEGRAM_BOT_TOKEN="SEU_TOKEN_AQUI"
```

---

### 5. Executar o bot

#### Linux / Bash / Zsh / Fish

```bash
python imobilia.py
```

#### Windows PowerShell

```powershell
.\.venv\Scripts\python.exe imobilia.py
```

Se tudo estiver correto, aparecerá no terminal:

```text
Imobilia+ iniciada. Pressione Ctrl+C para encerrar.
```

---

## 💬 Comandos disponíveis

| Comando | Função |
|---|---|
| `/start` | Inicia um novo atendimento |
| `/menu` | Retorna ao menu principal |
| `/ajuda` | Exibe instruções de uso |
| `/voltar` | Volta para a etapa anterior |
| `/cancelar` | Cancela a solicitação em andamento |
| `/status` | Exibe os protocolos registrados |
| `/apagar` | Exclui os dados locais do usuário |

---

## 🔄 Exemplo de fluxo de uso

1. O usuário envia `/start`;
2. o bot apresenta o menu principal;
3. o usuário escolhe um serviço;
4. o bot faz as perguntas da etapa correspondente;
5. o usuário responde às perguntas;
6. o bot mostra um resumo das respostas;
7. o usuário confirma a solicitação;
8. o sistema registra os dados localmente;
9. o bot gera um protocolo de atendimento.

---

## 🧪 Testes

O projeto possui testes automatizados em `test_imobilia.py`.

Para executar:

```bash
python -m unittest -v
```

Os testes ajudam a validar:
- criação do fluxo de atendimento;
- persistência dos dados;
- registro do protocolo;
- funcionamento dos comandos principais.

---

## 🔐 Observações importantes

- Este projeto é um **protótipo acadêmico**;
- os dados ficam armazenados **localmente** em `atendimentos.json`; não publique esse arquivo, o token nem a pasta `.venv`;
- o bot **não consulta imóveis reais**;
- o bot **não envia automaticamente a solicitação para um corretor**;
- a visita solicitada **não representa confirmação real de agendamento**;
- não é recomendado enviar dados sensíveis como CPF, RG, informações bancárias ou documentos.

---

## 📄 Relatório

O arquivo `Relatorio_ImobiliaMais.docx` contém o relatório solicitado pela atividade, descrevendo:

- objetivo do projeto;
- processo de desenvolvimento;
- tecnologias utilizadas;
- estrutura do código;
- rotinas de programação;
- testes realizados;
- conclusão.

> **Atenção:** antes de entregar, preencha no relatório o seu **nome completo** e **RA**.

---

## 👨‍💻 Autor

Projeto acadêmico desenvolvido para a atividade **N2** da disciplina.

Preencha no relatório:
- **Nome completo:** _Kauan Lucas Morbidelli Poliszuk Pereira_
- **RA:** _15423_

---

## 📷 Demonstração esperada

Ao iniciar o bot no Telegram, o usuário deve visualizar um menu semelhante a este:

- Comprar imóvel
- Alugar imóvel
- Anunciar imóvel
- Solicitar visita

Em seguida, o chatbot conduzirá o atendimento por etapas até a confirmação final.

---

## ✅ Conclusão

A **Imobilia+** é um protótipo de chatbot em Python preparado para integração com o Telegram. A lógica foi validada por testes locais; a execução real depende da configuração de um token válido e do teste no Telegram. O sistema automatiza o atendimento inicial de uma imobiliária, organiza respostas, oferece opções interativas e registra solicitações localmente, demonstrando na prática a aplicação de lógica de programação, estruturas de decisão, persistência de dados e integração com API.
