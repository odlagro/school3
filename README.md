# School (Flask + PostgreSQL)

## Rodando localmente (Windows)
```powershell
cd C:\codigo\school3
.\.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
# edite .env e defina SECRET_KEY e DATABASE_URL
# se for usar PostgreSQL local:
# DATABASE_URL=postgresql+psycopg2://school3_user:school3_pass@localhost:5432/school3
py init_db.py
py create_admin.py
py app.py
```
Acesse: http://127.0.0.1:5000/login

## Deploy no Railway
1. Suba o código no GitHub.
2. No Railway, crie um **New Project** > **Deploy from GitHub Repo** e selecione seu repositório.
3. Adicione um **PostgreSQL** (Add Plugin > PostgreSQL).
4. Em **Variables**, defina:
   - `DATABASE_URL` (use a URL fornecida pelo PostgreSQL do Railway — ajuste automático de `postgres://` acontece no código)
   - `SECRET_KEY` (uma string segura)
5. Em **Settings** > **Start Command** (ou use o `Procfile`):  
   `gunicorn -k gthread -w 1 -b 0.0.0.0:$PORT "app:create_app()"`
6. Faça o deploy. Depois rode uma vez o **init_db** e crie o primeiro usuário:
   - Em **Settings > Deployments > Shell**:
     ```bash
     python init_db.py && python create_admin.py
     ```
   - ou crie um **job**/execução manual semelhante.
