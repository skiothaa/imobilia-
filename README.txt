IMOBILIA+ — Chatbot de pré-atendimento imobiliário

1. No Telegram, abra @BotFather, envie /newbot e siga as instruções.
   Nome sugerido: Imobilia+. Escolha um username disponível terminado em bot.
   Guarde o token em segredo; não o inclua no trabalho.
2. Abra o terminal na pasta ImobiliaMais.

Linux (Bash/Zsh):
  python -m venv .venv
  source .venv/bin/activate
  python -m pip install -r requirements.txt
  export TELEGRAM_BOT_TOKEN='COLE_SEU_TOKEN_AQUI'
  python imobilia.py

Linux (Fish): use source .venv/bin/activate.fish e
  set -gx TELEGRAM_BOT_TOKEN 'COLE_SEU_TOKEN_AQUI'

Windows PowerShell (sem ativar ambiente virtual):
  py -m venv .venv
  .\.venv\Scripts\python.exe -m pip install -r requirements.txt
  $env:TELEGRAM_BOT_TOKEN='COLE_SEU_TOKEN_AQUI'
  .\.venv\Scripts\python.exe imobilia.py

3. Abra o bot criado, envie /start e escolha uma opção.
4. Para testar: selecione Comprar ou Alugar e responda às 31 perguntas;
   confirme o resumo. O protocolo e as respostas ficam em atendimentos.json.
   /voltar retorna à etapa anterior; /cancelar descarta o rascunho;
   /status lista protocolos; /apagar exclui os dados locais do chat.
5. Testes locais (com a dependência instalada): python -m unittest -v
6. Ctrl+C encerra o bot. Ele precisa estar em execução para responder.

Este protótipo não consulta imóveis reais nem envia dados a corretores.
As solicitações de visita não constituem agendamento confirmado.
Use dados fictícios para demonstrar. Não envie token, .venv ou atendimentos.json
com dados de usuários ao portal. Preencha nome e RA no relatório, revise o
código e faça o teste real pelo Telegram antes da entrega.
