# SEO Automation Agent — Phase 1

## What is included
- FastAPI backend with client CRUD endpoints
- SQLite database using SQLAlchemy 2
- Streamlit admin dashboard
- Separate client records and keyword/brand fields

## Requirements
- Windows 10/11
- Python 3.12 recommended
- VS Code or another editor

## 1. Create and activate virtual environment (PowerShell)
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation for this terminal, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 2. Configure environment
```powershell
Copy-Item .env.example .env
```
The default database is created at `data/seo_agent.db`. No API keys are needed in Phase 1.

## 3. Start the API
Open Terminal 1 in the project root:
```powershell
uvicorn main:app --reload
```
Check:
- http://127.0.0.1:8000/health
- http://127.0.0.1:8000/docs

## 4. Start the dashboard
Open Terminal 2 in the project root, activate the same virtual environment, then:
```powershell
streamlit run dashboard/dashboard.py
```
Open the local URL printed by Streamlit (normally http://localhost:8501).

## 5. Test
1. Open the Streamlit dashboard.
2. Add a test client with a valid website URL such as `https://example.com`.
3. Confirm it appears in Manage Clients.
4. Open FastAPI docs at `/docs` and test GET `/clients`.
5. Edit the client and confirm the changes persist after refreshing.
6. Delete the test client only after checking the record.

## API endpoints
- `GET /health`
- `POST /clients`
- `GET /clients`
- `GET /clients/{client_id}`
- `PUT /clients/{client_id}`
- `DELETE /clients/{client_id}`

## Important MVP limitations
- This is a local development build, not production-hardened.
- Authentication, user roles, encrypted credentials, migrations, audit controls and multi-tenant authorization are not implemented yet.
- Never store platform passwords in client records or Google Sheets.
- No submission automation is enabled in Phase 1.
