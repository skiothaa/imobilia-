"""Imobilia+ | Chatbot de pré-atendimento imobiliário no Telegram."""
import json
import os
import time
from pathlib import Path
from datetime import datetime, timezone
from uuid import uuid4
import requests

# Cada pergunta contém uma chave, o texto e as opções disponíveis.
# Uma lista vazia indica que a resposta será digitada pelo usuário.
def pergunta(chave, texto, *opcoes):
    return (chave, texto, opcoes)

BUSCA = [
    pergunta('tipo', 'Qual tipo de imóvel você procura?', 'Casa', 'Apartamento', 'Terreno', 'Comercial'),
    pergunta('cidade', 'Em qual cidade você procura? Digite cidade e UF.'),
    pergunta('bairro', 'Qual bairro ou região? Digite ou informe Sem preferência.'),
    pergunta('finalidade', 'Qual a finalidade?', 'Moradia', 'Investimento', 'Atividade comercial', 'Outra'),
    pergunta('orcamento', 'Qual seu orçamento máximo em reais? Digite apenas números (mensal para aluguel; total para compra).'),
    pergunta('negociacao', 'O orçamento é negociável?', 'Sim', 'Não', 'A avaliar'),
    pergunta('prazo', 'Quando pretende fechar negócio?', 'Até 30 dias', 'Até 90 dias', 'Mais de 90 dias', 'Sem prazo'),
    pergunta('area', 'Qual área mínima desejada?', 'Até 50 m²', '51 a 100 m²', '101 a 200 m²', 'Acima de 200 m²', 'Sem preferência'),
    pergunta('quartos', 'Quantos quartos?', '1', '2', '3 ou mais', 'Não se aplica'),
    pergunta('banheiros', 'Quantos banheiros?', '1', '2', '3 ou mais', 'Sem preferência'),
    pergunta('suites', 'Precisa de suíte?', 'Sim', 'Não', 'Não se aplica'),
    pergunta('garagem', 'Quantas vagas de garagem?', 'Nenhuma', '1', '2 ou mais', 'Sem preferência'),
    pergunta('mobilia', 'Prefere imóvel mobiliado?', 'Sim', 'Não', 'Indiferente'),
    pergunta('estado', 'Qual estado de conservação?', 'Novo', 'Usado', 'Aceito reforma', 'Indiferente'),
    pergunta('andar', 'Qual preferência de andar?', 'Térreo', 'Andar baixo', 'Andar alto', 'Não se aplica'),
    pergunta('elevador', 'Elevador é necessário?', 'Sim', 'Não', 'Não se aplica'),
    pergunta('acessibilidade', 'Deseja recursos de acessibilidade?', 'Sim', 'Não', 'Sem preferência'),
    pergunta('pets', 'Precisa que o imóvel aceite animais?', 'Sim', 'Não', 'Indiferente'),
    pergunta('externa', 'Qual área externa deseja?', 'Varanda', 'Quintal', 'Qualquer uma', 'Nenhuma exigência'),
    pergunta('lazer', 'Área de lazer é importante?', 'Sim', 'Não', 'Indiferente'),
    pergunta('seguranca', 'Qual recurso de segurança prefere?', 'Portaria', 'Controle de acesso', 'Sem preferência'),
    pergunta('condominio', 'Aceita imóvel em condomínio?', 'Sim', 'Não', 'Indiferente'),
    pergunta('transporte', 'Precisa de transporte público próximo?', 'Sim', 'Não', 'Indiferente'),
    pergunta('comercio', 'Qual serviço deseja ter próximo?', 'Mercado', 'Escola', 'Saúde', 'Sem preferência'),
    pergunta('localizacao', 'Qual característica da região prefere?', 'Centro', 'Região tranquila', 'Próximo ao trabalho', 'Indiferente'),
    pergunta('pagamento', 'Qual modalidade de negociação?', 'À vista / pagamento direto', 'Financiamento (compra)', 'Garantia locatícia (aluguel)', 'A definir'),
    pergunta('documentos', 'Deseja orientação sobre documentação?', 'Sim', 'Não'),
    pergunta('visita', 'Tem interesse em uma visita?', 'Sim', 'Não', 'Mais adiante'),
    pergunta('periodo', 'Qual período prefere para atendimento ou visita?', 'Manhã', 'Tarde', 'Noite', 'A combinar'),
    pergunta('contato', 'Como prefere prosseguir?', 'Pelo Telegram', 'A combinar posteriormente'),
    pergunta('observacoes', 'Alguma observação adicional? Digite ou informe Nenhuma. Não envie dados sensíveis.'),
]
ANUNCIO = [
    pergunta('operacao', 'Deseja anunciar para venda ou aluguel?', 'Venda', 'Aluguel'),
    pergunta('tipo', 'Qual o tipo de imóvel?', 'Casa', 'Apartamento', 'Terreno', 'Comercial'),
    pergunta('cidade', 'Em qual cidade e UF?'),
    pergunta('bairro', 'Qual o bairro? Não informe endereço completo.'),
    pergunta('orcamento', 'Qual o valor pretendido em reais? Digite apenas números.'),
    pergunta('area', 'Qual a área aproximada em m²?'),
    pergunta('estado', 'Qual o estado do imóvel?', 'Novo', 'Usado', 'Precisa de reforma'),
    pergunta('disponibilidade', 'Está disponível?', 'Sim', 'Em breve'),
    pergunta('periodo', 'Qual período prefere para atendimento?', 'Manhã', 'Tarde', 'A combinar'),
    pergunta('observacoes', 'Descreva brevemente o imóvel, sem dados pessoais.'),
]
VISITA = [
    pergunta('referencia', 'Qual a referência ou descrição do imóvel?'),
    pergunta('cidade', 'Em qual cidade e UF?'),
    pergunta('dia', 'Qual dia prefere? Digite a data desejada.'),
    pergunta('periodo', 'Qual período?', 'Manhã', 'Tarde', 'A combinar'),
    pergunta('modalidade', 'Qual modalidade?', 'Presencial', 'Virtual'),
    pergunta('observacoes', 'Alguma observação? Digite ou informe Nenhuma.'),
]
SERVICOS = {'Comprar imóvel': BUSCA, 'Alugar imóvel': BUSCA,
            'Anunciar imóvel': ANUNCIO, 'Solicitar visita': VISITA}
MENU = pergunta('servico', '🏠 Bem-vindo à Imobilia+! Como podemos ajudar?', *SERVICOS)
CONFIRMACAO = pergunta('confirmar', 'Deseja registrar a solicitação localmente?', 'Confirmar', 'Cancelar')

class TelegramBot:
    def __init__(self, token=None, arquivo=None):
        self.token = (token if token is not None else os.getenv('TELEGRAM_BOT_TOKEN', '')).strip()
        if not self.token:
            raise RuntimeError('Defina a variável TELEGRAM_BOT_TOKEN antes de iniciar.')
        self.url_base = f'https://api.telegram.org/bot{self.token}'
        self.arquivo = Path(arquivo) if arquivo else Path(__file__).with_name('atendimentos.json')
        self.clientes = self.carregar_clientes()
        self.http = requests.Session()

    def carregar_clientes(self):
        try:
            dados = json.loads(self.arquivo.read_text(encoding='utf-8'))
            if not isinstance(dados, dict):
                raise ValueError('Formato de armazenamento inválido.')
            return dados
        except FileNotFoundError:
            return {}

    def salvar_clientes(self):
        temporario = self.arquivo.with_suffix('.tmp')
        temporario.write_text(json.dumps(self.clientes, ensure_ascii=False, indent=2), encoding='utf-8')
        os.chmod(temporario, 0o600)
        os.replace(temporario, self.arquivo)

    @staticmethod
    def novo_cliente():
        return {'servico': None, 'etapa': 0, 'respostas': {}, 'registros': [], 'sessao': uuid4().hex[:10]}

    def fluxo(self, cliente):
        perguntas = SERVICOS[cliente['servico']]
        # Ajusta as opções para compra ou aluguel, sem alterar a lista original.
        if cliente['servico'] in ('Comprar imóvel', 'Alugar imóvel'):
            modalidade = ('À vista', 'Financiamento', 'A definir') if cliente['servico'] == 'Comprar imóvel' else ('Caução', 'Fiador', 'Seguro-fiança', 'A definir')
            perguntas = [pergunta(k, t, *modalidade) if k == 'pagamento' else (k, t, o) for k, t, o in perguntas]
        return perguntas

    def teclado(self, cliente, opcoes):
        # Identifica a sessão e etapa para rejeitar cliques em menus antigos.
        return [[{'text': f'{i}. {opcao}', 'callback_data': f"{cliente['sessao']}:{cliente['etapa']}:{i}"}]
                for i, opcao in enumerate(opcoes, 1)]

    def resumo(self, cliente):
        linhas = [f"Serviço: {cliente['servico']}"]
        for chave, _, _ in self.fluxo(cliente):
            if chave in cliente['respostas']:
                linhas.append(f"{chave.capitalize()}: {cliente['respostas'][chave]}")
        return '\n'.join(linhas)

    def mostrar_etapa(self, cliente, aviso=''):
        prefixo = aviso + '\n\n' if aviso else ''
        if not cliente['servico']:
            texto = MENU[1] + '\nProtótipo acadêmico: respostas são armazenadas neste computador. Não envie CPF, documentos ou dados bancários.'
            opcoes = MENU[2]
        else:
            fluxo = self.fluxo(cliente)
            indice = cliente['etapa'] - 1
            if indice == len(fluxo):
                texto = '📋 Confira sua solicitação:\n' + self.resumo(cliente) + '\n\n' + CONFIRMACAO[1]
                opcoes = CONFIRMACAO[2]
            else:
                _, texto, opcoes = fluxo[indice]
                texto = f'Etapa {cliente["etapa"] + 1}/{len(fluxo) + 2}\n{texto}'
        if opcoes:
            texto += '\n' + '\n'.join(f'{i} - {o}' for i, o in enumerate(opcoes, 1))
            texto += '\nToque em uma opção ou digite seu número.'
        return prefixo + texto, self.teclado(cliente, opcoes)

    def reiniciar(self, cliente):
        registros = cliente['registros']
        cliente.clear()
        cliente.update(self.novo_cliente())
        cliente['registros'] = registros

    def criar_resposta(self, chat_id, texto):
        cliente = self.clientes.setdefault(str(chat_id), self.novo_cliente())
        texto = str(texto).strip()
        comando = texto.lower()
        if comando in ('/start', '/menu', '/cancelar'):
            self.reiniciar(cliente)
            self.salvar_clientes()
            return self.mostrar_etapa(cliente, 'Atendimento anterior não confirmado foi descartado.' if comando == '/cancelar' else '')
        if comando == '/ajuda':
            return self.mostrar_etapa(cliente, '/start ou /menu: novo atendimento; /voltar: etapa anterior; /cancelar: descartar rascunho; /status: protocolos; /apagar: excluir seus dados.')
        if comando == '/apagar':
            del self.clientes[str(chat_id)]
            self.salvar_clientes()
            return 'Seus dados locais foram excluídos. Digite /start para recomeçar.', []
        if comando == '/status':
            linhas = [f"{r['protocolo']} — {r['servico']} — registrado localmente" for r in cliente['registros'][-10:]]
            return self.mostrar_etapa(cliente, '\n'.join(linhas) or 'Nenhum protocolo registrado.')
        if comando == '/voltar':
            if cliente['etapa'] <= 1:
                self.reiniciar(cliente)
            else:
                cliente['etapa'] -= 1
                chave = self.fluxo(cliente)[cliente['etapa'] - 1][0]
                cliente['respostas'].pop(chave, None)
            self.salvar_clientes()
            return self.mostrar_etapa(cliente)
        if not cliente['servico']:
            chave, _, opcoes = MENU
        elif cliente['etapa'] == len(self.fluxo(cliente)) + 1:
            chave, _, opcoes = CONFIRMACAO
        else:
            chave, _, opcoes = self.fluxo(cliente)[cliente['etapa'] - 1]
        if ':' in texto and len(texto.split(':')) == 3 and texto.split(':')[1].isdigit():
            sessao, etapa, escolha = texto.split(':')
            if sessao != cliente['sessao'] or int(etapa) != cliente['etapa']:
                return self.mostrar_etapa(cliente, 'Este botão pertence a uma etapa anterior.')
            texto = escolha
        if opcoes:
            if texto.isascii() and texto.isdigit() and len(texto) <= 2 and 1 <= int(texto) <= len(opcoes):
                valor = opcoes[int(texto) - 1]
            else:
                valor = next((o for o in opcoes if o.casefold() == texto.casefold()), None)
            if valor is None:
                return self.mostrar_etapa(cliente, 'Opção inválida. Escolha uma das opções disponíveis.')
        else:
            if not texto or len(texto) > 70 or texto.startswith('/'):
                return self.mostrar_etapa(cliente, 'Digite uma resposta de 1 a 70 caracteres.')
            if chave == 'orcamento' and (not texto.isascii() or not texto.isdigit() or not 0 < int(texto) <= 1000000000):
                return self.mostrar_etapa(cliente, 'Informe um valor inteiro positivo de até 1 bilhão, sem pontos ou vírgulas.')
            valor = texto
        if chave == 'servico':
            cliente['servico'] = valor
            cliente['etapa'] = 1
        elif chave == 'confirmar':
            if valor == 'Cancelar':
                self.reiniciar(cliente)
                self.salvar_clientes()
                return self.mostrar_etapa(cliente, 'Solicitação cancelada.')
            protocolo = 'IMB-' + uuid4().hex[:12].upper()
            cliente['registros'].append({'protocolo': protocolo, 'servico': cliente['servico'], 'respostas': dict(cliente['respostas']), 'data': datetime.now(timezone.utc).isoformat()})
            self.reiniciar(cliente)
            self.salvar_clientes()
            return self.mostrar_etapa(cliente, f'✅ Solicitação registrada! Protocolo: {protocolo}. Registro local de demonstração; não foi enviado a um corretor e não confirma uma visita.')
        else:
            cliente['respostas'][chave] = valor
            cliente['etapa'] += 1
        self.salvar_clientes()
        return self.mostrar_etapa(cliente)

    def api(self, metodo, dados, timeout=20):
        resposta = self.http.post(f'{self.url_base}/{metodo}', json=dados, timeout=timeout)
        resposta.raise_for_status()
        resultado = resposta.json()
        if not resultado.get('ok'):
            raise RuntimeError('A API do Telegram recusou a operação.')
        return resultado['result']

    def obter_novas_mensagens(self, update_id):
        dados = {'timeout': 30, 'allowed_updates': ['message', 'callback_query']}
        if update_id is not None:
            dados['offset'] = update_id + 1
        return self.api('getUpdates', dados, 40)

    def responder(self, resposta, chat_id, teclado=None):
        dados = {'chat_id': chat_id, 'text': resposta}
        if teclado:
            dados['reply_markup'] = {'inline_keyboard': teclado}
        self.api('sendMessage', dados)

    def responder_callback(self, callback_id):
        self.api('answerCallbackQuery', {'callback_query_id': callback_id})

    def iniciar(self):
        update_id = None
        print('Imobilia+ iniciada. Pressione Ctrl+C para encerrar.')
        while True:
            try:
                atualizacoes = self.obter_novas_mensagens(update_id)
                for dado in atualizacoes:
                    update_id = dado['update_id']
                    callback = dado.get('callback_query')
                    mensagem = callback.get('message', {}) if callback else dado.get('message', {})
                    chat = mensagem.get('chat', {})
                    if callback:
                        self.responder_callback(callback['id'])
                    if chat.get('type') != 'private':
                        continue  # Evita misturar dados de clientes em grupos.
                    texto = callback.get('data', '') if callback else mensagem.get('text', '')
                    if texto:
                        resposta, teclado = self.criar_resposta(chat['id'], texto)
                        self.responder(resposta, chat['id'], teclado)
            except (requests.RequestException, ValueError, KeyError, RuntimeError, OSError) as erro:
                # Não imprime URLs de exceções, pois podem conter o token.
                print(f'Falha de operação: {type(erro).__name__}. Nova tentativa em 5 segundos.')
                time.sleep(5)

if __name__ == '__main__':
    try:
        TelegramBot().iniciar()
    except KeyboardInterrupt:
        print('\nImobilia+ encerrada.')
