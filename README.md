# Tarazu AI — React + FastAPI proof build

Computer-vision project for packaged-goods compliance (Legal Metrology + FSSAI),
rebuilt as a small full-stack proof: React frontend + FastAPI backend.
Built by Mohammad Arsalan Mohammad Rafi (B.Tech CSE '28) with team Tarazu AI.
Presented at Phaltan; taken through Seva SARVAH evaluation (Dec 2026).

## Run it

Backend:
```bash
cd backend
pip install -r requirements.txt
uvicorn app:app --reload --port 8000
# API docs: http://localhost:8000/docs
```

Frontend (second terminal):
```bash
cd frontend
npm install
npm run dev
# http://localhost:5173
```

Tests:
```bash
cd backend && pytest -q
```

## API
- `GET /health` · `GET /products` (8 seeded demo products) · `GET /products/{id}`
- `POST /check {"product_id": 2}` → Rule 6 issues, Rule 7 issues, verdict

## What it checks
- Rule 6 declarations: manufacturer, MRP, net quantity, best-before
- Rule 7 / unit-price consistency, short-weight / shrinkflation flag, FSSAI licence presence

## Honest demo limits
- Seeded illustrative products, not real brands; scan is simulated by selecting a product
- No OCR/camera extraction in this proof build yet; QR in earlier prototype was a demo pattern
- Local prototype, not deployed; compliance rules are simplified for demonstration, not legal advice

## Stack
Python · FastAPI · Pydantic · pytest · React · Vite
