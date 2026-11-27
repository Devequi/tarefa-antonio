import re
import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import HistoricoPesquisa

@api_view(['GET'])
def buscar_cep(request, cep):
    if not re.fullmatch(r'[0-9]{5}-?[0-9]{3}', cep):
        return Response({'erro': 'CEP inválido. Informe oito dígitos.'}, status=400)
    cep = cep.replace('-', '')
    url_viacep = f'https://viacep.com.br/ws/{cep}/json/'
    try:
        resposta_viacep = requests.get(url_viacep, timeout=10)
        if resposta_viacep.status_code != 200:
            return Response({'erro': 'Falha ao consultar a API externa.'}, status=500)
        dados = resposta_viacep.json()
    except (requests.RequestException, ValueError):
        return Response({'erro': 'Falha ao consultar a API externa.'}, status=500)
    if 'erro' in dados:
        return Response({'erro': 'CEP não encontrado.'}, status=404)
    HistoricoPesquisa.objects.create(
        cep=dados.get('cep', cep),
        cidade=dados.get('localidade', ''),
        estado=dados.get('uf', ''),
    )
    return Response({
        'mensagem': 'Dados consumidos e salvos no banco com sucesso!',
        'endereco': dados.get('logradouro', ''),
        'bairro': dados.get('bairro', ''),
        'cidade': dados.get('localidade', ''),
        'estado': dados.get('uf', ''),
    })
