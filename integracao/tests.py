from unittest.mock import patch
import requests
from django.urls import reverse
from rest_framework.test import APITestCase
from .models import HistoricoPesquisa

class ConsultaCEPTests(APITestCase):
    @patch('integracao.views.requests.get')
    def test_cep_valido_salva_historico(self, get):
        get.return_value.status_code = 200
        get.return_value.json.return_value = {
            'cep': '01001-000', 'logradouro': 'Praça da Sé', 'bairro': 'Sé',
            'localidade': 'São Paulo', 'uf': 'SP',
        }
        resposta = self.client.get(reverse('buscar_cep', args=['01001000']))
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.json()['cidade'], 'São Paulo')
        registro = HistoricoPesquisa.objects.get()
        self.assertEqual(registro.cep, '01001-000')
        self.assertEqual(registro.cidade, 'São Paulo')
        self.assertEqual(registro.estado, 'SP')
        self.assertIsNotNone(registro.data_pesquisa)
        get.assert_called_once_with('https://viacep.com.br/ws/01001000/json/', timeout=10)

    @patch('integracao.views.requests.get')
    def test_cep_inexistente_nao_salva(self, get):
        get.return_value.status_code = 200
        get.return_value.json.return_value = {'erro': True}
        resposta = self.client.get(reverse('buscar_cep', args=['00000000']))
        self.assertEqual(resposta.status_code, 404)
        self.assertFalse(HistoricoPesquisa.objects.exists())

    @patch('integracao.views.requests.get')
    def test_cep_invalido_nao_consulta_api(self, get):
        resposta = self.client.get(reverse('buscar_cep', args=['123']))
        self.assertEqual(resposta.status_code, 400)
        get.assert_not_called()
        self.assertFalse(HistoricoPesquisa.objects.exists())

    @patch('integracao.views.requests.get')
    def test_falha_api_nao_salva(self, get):
        get.side_effect = requests.Timeout()
        resposta = self.client.get(reverse('buscar_cep', args=['01001000']))
        self.assertEqual(resposta.status_code, 500)
        self.assertFalse(HistoricoPesquisa.objects.exists())

    @patch('integracao.views.requests.get')
    def test_consultas_repetidas_geram_registros(self, get):
        get.return_value.status_code = 200
        get.return_value.json.return_value = {
            'cep': '01001-000', 'localidade': 'São Paulo', 'uf': 'SP',
        }
        url = reverse('buscar_cep', args=['01001000'])
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertEqual(HistoricoPesquisa.objects.count(), 2)
