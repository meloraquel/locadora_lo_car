# Locadora

Sistema web para gerenciar carros, clientes e locações, desenvolvido com Django.

## Funcionalidades

- Cadastro e consulta de carros, com valor da diária e disponibilidade.
- Cadastro e consulta de clientes.
- Registro de locações associando um cliente e um carro.
- Cálculo automático do valor total da locação.
- Controle de devolução e disponibilidade dos carros.
- Administração dos registros pelo Django Admin.

## Tecnologias

- Python
- Django 6.1.3
- SQLite
- Bootstrap 5, carregado por CDN

## Requisitos

- Python instalado.
- Git.
- Acesso à internet para instalar as dependências. A interface também carrega o Bootstrap por CDN.

## Como executar no Windows

Clone o repositório e entre na pasta do projeto:

```powershell
git clone https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git
cd SEU_REPOSITORIO
```

Crie e ative um ambiente virtual, instale as dependências e prepare o banco:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
```

Para acessar o Django Admin, crie um usuário:

```powershell
python manage.py createsuperuser
```

Inicie o servidor local:

```powershell
python manage.py runserver
```

Abra <http://127.0.0.1:8000/> no navegador.

## Páginas

- `/` — página inicial.
- `/carros/` — lista de carros; use **Novo carro** para cadastrar.
- `/clientes/` — lista de clientes; use **Novo cliente** para cadastrar.
- `/locacoes/` — lista de locações; use **Nova locação** para cadastrar e acompanhar devoluções.
- `/admin/` — área administrativa do Django.

O banco começa vazio. Cadastre primeiro os carros e clientes antes de criar locações.

## Testes

Para executar os testes do projeto:

```powershell
python manage.py test
```

## Observações

- O arquivo `db.sqlite3` é local e não é enviado ao Git; `python manage.py migrate` cria um banco novo.
- As pastas `migrations/` e o arquivo `requirements.txt` devem permanecer no repositório.
- As configurações atuais são voltadas para desenvolvimento local. Antes de publicar o sistema em produção, configure uma chave secreta fora do código, desative `DEBUG` e ajuste `ALLOWED_HOSTS` e as demais configurações de segurança.
