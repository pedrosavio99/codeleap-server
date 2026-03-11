# CodeLeap Server - Backend (Django + DRF)

**Desenvolvido por Pedro Sávio**
🌐 Portfolio: https://psvo.netlify.app

---

## 📋 Sobre o Projeto

API completa estilo **CodeLeap** (posts + comentários + likes) construída com **Django REST Framework** e banco **Neon (PostgreSQL)**.

O projeto foi desenvolvido com foco em:

* **performance**
* **escalabilidade**
* **boa experiência para frontend**

Implementa **infinite scroll + polling adaptativo de novos posts**, técnica utilizada por grandes plataformas.

Projeto **100% funcional**, organizado e pronto para deploy.

---

## 🚀 Tecnologias Utilizadas

* Python **3.11**
* **Django 5**
* **Django REST Framework**
* **PostgreSQL (Neon Serverless)**
* **Cursor-based pagination**
* **Polling adaptativo (`created__gt`)**
* Autenticação simples via **header `X-Username`**
* `psycopg2-binary`
* `python-dotenv`

---

## ✨ Funcionalidades

* ✅ Criar posts
* ✅ Editar posts (apenas o dono)
* ✅ Excluir posts (apenas o dono)
* ✅ Curtir / descurtir posts (toggle)
* ✅ Comentários em posts
* ✅ **Paginação com 3 posts por página**
* ✅ **Infinite Scroll**
* ✅ **Polling inteligente para novos posts**
* ✅ Campo `is_owner` automático
* ✅ Proteção de ownership (`PermissionDenied`)
* ✅ Ordenação por data decrescente

---

## 🧠 Destaques de Arquitetura

* Cursor-based pagination (mais eficiente que offset)
* Polling inteligente com `created__gt`
* `SerializerMethodField` para cálculo de `is_owner`
* ViewSets organizados
* Actions customizadas (`like` e `comment`)
* Modelos leves e performáticos
* Preparado para **WebSocket / Django Channels** no futuro

---

## 📡 Endpoints Principais

| Método | Endpoint                                    | Descrição              |
| ------ | ------------------------------------------- | ---------------------- |
| GET    | `/api/posts/?username=XXX&page=1`           | Lista paginada         |
| GET    | `/api/posts/?username=XXX&created__gt=DATE` | Polling de novos posts |
| POST   | `/api/posts/`                               | Criar post             |
| PUT    | `/api/posts/<id>/`                          | Editar post            |
| DELETE | `/api/posts/<id>/`                          | Excluir post           |
| POST   | `/api/posts/<id>/like/`                     | Curtir / descurtir     |
| POST   | `/api/posts/<id>/comment/`                  | Adicionar comentário   |

Header obrigatório para ações autenticadas:

```
X-Username: seu_usuario
```

---

## 🛠️ Como Rodar Localmente

### 1️⃣ Clone o repositório

```
git clone <seu-repo>
cd codeleap-server
```

### 2️⃣ Crie o ambiente virtual

```
python -m venv venv
```

### 3️⃣ Ative o ambiente

Windows:

```
venv\Scripts\activate
```

Linux / Mac:

```
source venv/bin/activate
```

### 4️⃣ Instale as dependências

```
pip install -r requirements.txt
```

### 5️⃣ Configure o `.env`

Crie um arquivo `.env`:

```
DB_NAME=...
DB_USER=...
DB_PASSWORD=...
DB_HOST=...
DB_PORT=5432
```

### 6️⃣ Rode as migrations

```
python manage.py migrate
```

### 7️⃣ Inicie o servidor

```
python manage.py runserver
```

API disponível em:

```
http://127.0.0.1:8000/api/posts/
```

---

## 📦 Pronto para Deploy

Compatível com:

* Railway
* Render
* Fly.io

Recomendações:

* **Gunicorn**
* **Whitenoise**
* Banco **Neon Serverless**

---

## 👨‍💻 Autor

**Pedro Sávio**
Full Stack Developer

🌐 https://psvo.netlify.app

---

⭐ Se esse projeto te ajudou ou foi interessante, considere dar uma estrela no repositório!
