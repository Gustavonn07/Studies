```bash
cd backend
python -m venv .venv
.venv\Scripts\activate # Ou source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```