# Portfólio Digital de Artes

Aplicação web em **Django + PostgreSQL** para um artista independente divulgar seu acervo
(sem fins comerciais). Galeria pública responsiva em preto e branco e painel administrativo
em português para gerenciar obras e categorias.

## Requisitos

- Docker e Docker Compose instalados
- **Não é preciso instalar nada via pip**: o container instala Django, Pillow e psycopg sozinho.

---

## 1. Primeira vez (rodar só uma vez)

**1.1. Liberar o Docker para o seu usuário** (evita o erro `permission denied ... docker.sock`)

```bash
sudo usermod -aG docker $USER
newgrp docker
```

> Se ainda der `permission denied`, saia e entre de novo na sessão (ou reinicie o computador).

**1.2. Entrar na pasta do projeto e criar o `.env`**

```bash
cd ~/projeto_artes_faculdade
cp -n .env.example .env   # -n: não sobrescreve se o .env já existir
```

Abra o `.env` e ajuste `ARTISTA_NOME`, `ARTISTA_BIO` e, se quiser, as senhas.

**1.3. Construir e subir os containers** (`web` + `db`)

```bash
docker compose up --build -d
```

**1.4. Criar as tabelas no banco (migrações)**

```bash
docker compose exec web python manage.py migrate
```

**1.5. Criar o usuário do painel (superusuário)**

```bash
docker compose exec web python manage.py createsuperuser
```

Informe usuário, e-mail (pode deixar em branco) e senha.

**1.6. Carregar as obras iniciais** (as 6 imagens em `dados_iniciais/obras/`)

```bash
docker compose exec web python manage.py carregar_obras
```

Cria as categorias e cadastra as obras com título, data e descrição (tudo pode ser editado
depois no painel). Pode rodar de novo sem duplicar.

**1.7. Acessar**

- Galeria pública: http://localhost:8000
- Painel do artista: http://localhost:8000/admin

---

## 2. Dia a dia

```bash
cd ~/projeto_artes_faculdade

docker compose up -d          # ligar o site
docker compose down           # desligar (obras e imagens continuam salvas)
docker compose logs -f web    # ver mensagens/erros do servidor (Ctrl+C para sair)
docker compose ps             # ver se os containers estão rodando
```

Quando precisar:

```bash
docker compose up --build -d                                # após alterar requirements.txt ou Dockerfile
docker compose exec web python manage.py migrate            # após alterar models.py (depois de makemigrations)
docker compose exec web python manage.py makemigrations     # gerar migrações após alterar models.py
docker compose exec web python manage.py createsuperuser    # criar outro usuário do painel
docker compose exec web python manage.py changepassword NOME_DO_USUARIO  # trocar senha
```

> Alterações em templates, CSS e arquivos `.py` são aplicadas automaticamente,
> basta recarregar a página no navegador.

---

## 3. Como usar o painel

1. Acesse http://localhost:8000/admin e faça login.
2. Em **Categorias**, cadastre as categorias (ex.: Pintura, Desenho, Fotografia).
3. Em **Obras**, clique em **Adicionar obra**, preencha título, categoria, data, descrição e
   envie a imagem. A obra aparece imediatamente na galeria.

---

## 4. Problemas comuns

| Problema | Solução |
|---|---|
| `permission denied ... /var/run/docker.sock` | Rode o passo 1.1 e saia/entre de novo na sessão. |
| `port is already allocated` (porta 8000 ocupada) | Feche o outro programa na porta 8000 ou troque `"8000:8000"` por `"8001:8000"` no `docker-compose.yml`. |
| Página de erro `relation ... does not exist` | Faltou rodar as migrações (passo 1.4). |
| Editor acusa `Import "django" could not be resolved` | Opcional, só para o editor: `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt` e selecione `.venv/bin/python` como interpretador. |
| Quero apagar tudo e começar do zero | `docker compose down -v` (**apaga banco e imagens enviadas**) e repita a seção 1 a partir do 1.3. |

---

## Estrutura

```
portfolio/        # configurações do projeto (settings, urls)
galeria/          # app: models, admin, views, urls
templates/        # base.html, galeria/lista.html, galeria/detalhe.html
static/css/       # estilo monocromático
media/obras/      # imagens enviadas (volume Docker)
```

## Observações

- Os arquivos de mídia são servidos pelo Django apenas com `DJANGO_DEBUG=True`
  (ambiente de desenvolvimento). Em produção, use um servidor web (ex.: Nginx) para servir
  `/media/` e `/static/`, e defina `DJANGO_DEBUG=False`, uma `DJANGO_SECRET_KEY` forte e
  `DJANGO_ALLOWED_HOSTS` com o seu domínio.
- Nome e bio do artista são configurados no `.env` (`ARTISTA_NOME` e `ARTISTA_BIO`).
