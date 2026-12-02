import tempfile
import unittest
from pathlib import Path
from imobilia import TelegramBot, BUSCA

class TestBot(unittest.TestCase):
    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()
        self.arquivo = Path(self.pasta.name) / 'dados.json'
        self.bot = TelegramBot('token-ficticio', self.arquivo)

    def tearDown(self):
        self.pasta.cleanup()

    def responder(self, texto, chat=1):
        return self.bot.criar_resposta(chat, texto)

    def preencher(self, servico):
        self.responder('/start')
        self.responder(str(servico))
        cliente = self.bot.clientes['1']
        fluxo = self.bot.fluxo(cliente)
        for chave, _, opcoes in fluxo:
            valor = '1' if opcoes else ('2500' if chave == 'orcamento' else 'Exemplo')
            self.responder(valor)
        return len(fluxo)

    def test_compra(self):
        self.assertEqual(self.preencher(1), 31)
        texto, _ = self.responder('1')
        self.assertIn('IMB-', texto)
        self.assertEqual(len(self.bot.clientes['1']['registros'][0]['respostas']), 31)

    def test_aluguel(self):
        self.assertEqual(self.preencher(2), 31)
        self.responder('Confirmar')
        self.assertEqual(self.bot.clientes['1']['registros'][0]['respostas']['pagamento'], 'Caução')

    def test_anuncio(self):
        self.assertEqual(self.preencher(3), 10)
        self.assertIn('IMB-', self.responder('1')[0])

    def test_visita_cancelada(self):
        self.assertEqual(self.preencher(4), 6)
        self.responder('2')
        self.assertFalse(self.bot.clientes['1']['registros'])

    def test_validacao_e_voltar(self):
        _, teclado = self.responder('/start')
        antigo = teclado[0][0]['callback_data']
        self.responder(antigo)
        self.assertIn('anterior', self.responder(antigo)[0])
        self.assertIn('inválida', self.responder('99')[0])
        self.responder('1')
        self.responder('Cidade')
        self.responder('Bairro')
        self.responder('1')
        self.assertIn('positivo', self.responder('-500')[0])
        self.responder('3000')
        self.responder('/voltar')
        self.assertNotIn('orcamento', self.bot.clientes['1']['respostas'])

    def test_persistencia_e_isolamento(self):
        self.preencher(1)
        self.responder('1')
        self.responder('2', 2)
        outro = TelegramBot('token-ficticio', self.arquivo)
        self.assertEqual(len(outro.clientes['1']['registros']), 1)
        self.assertEqual(outro.clientes['2']['servico'], 'Alugar imóvel')
        outro.criar_resposta(1, '/apagar')
        self.assertNotIn('1', outro.clientes)

if __name__ == '__main__':
    unittest.main()
