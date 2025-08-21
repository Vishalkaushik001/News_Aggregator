
# News Aggregator — Modern Frontend (VS Code ready)

Upgraded project with Bootstrap 5 UI, dark/light toggle, categories, search, and NewsAPI.org integration.
Created on 2025-08-20.

## Quick start (Windows / PowerShell)
1. Extract the ZIP and open the folder in VS Code.
2. Create virtualenv and activate:
```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```
3. Install dependencies:
```bash
pip install -r requirements.txt
```
4. Copy `.env.sample` to `.env` and add your `NEWS_API_KEY` (get one at https://newsapi.org/ ).
```powershell
copy .env.sample .env
```
5. Run migrations and seed demo data:
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py seed_demo
```
6. Run the server:
```bash
python manage.py runserver
```
Open http://127.0.0.1:8000

If NewsAPI fails or your key is missing, the site will show seeded demo articles as a fallback.
