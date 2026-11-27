# Atividade 4 — Persistência de dados

API REST desenvolvida com Django e Django REST Framework para consultar CEPs na API ViaCEP e registrar automaticamente cada consulta bem-sucedida no SQLite utilizando o ORM do Django.

## Executar localmente

Na pasta que contém `manage.py`, execute no PowerShell:

```powershell
python -m pip install --user --no-cache-dir -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Os comandos acima usam a instalação do Python do usuário, sem exigir ambiente virtual. Se já estiver usando um ambiente virtual ativado, remova `--user`. É necessário espaço disponível para as dependências e acesso à internet para instalá-las e consultar o ViaCEP.

## Consultas

- [São Paulo](http://127.0.0.1:8000/api/consulta-cep/01001000/)
- [Brasília](http://127.0.0.1:8000/api/consulta-cep/70040900/)
- [Painel administrativo](http://127.0.0.1:8000/admin/)

Após uma consulta bem-sucedida, o registro aparece no modelo HistoricoPesquisa do painel administrativo. O banco `db.sqlite3` é criado localmente por `migrate` e não é versionado.

## Testes

```powershell
python manage.py test
```

Os testes simulam a resposta do ViaCEP para verificar persistência, CEP inválido, CEP inexistente, falha externa e consultas repetidas, sem depender da internet.

## Fluxo

Navegador → Django → ViaCEP → Django ORM → SQLite → resposta JSON.

Este projeto é destinado a execução local para fins didáticos; não é uma configuração de produção.
