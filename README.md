# Fraud Detection MVP

An investor-ready proof-of-concept for a fintech fraud platform that combines:
- device identity hashing (IMEI simulation)
- mock permissioned blockchain audit
- telecom fraud signals
- rule-based risk scoring
- fast-path fraud blocking before OTP

## Why this MVP matters

This project demonstrates the critical security pattern:
- **Device hash mismatch → immediate BLOCK**
- **SIM swap / cloned device detection before OTP**
- **Immutable fraud event logging with mock blockchain**
- **Clear APPROVE / STEP_UP / BLOCK decision flow**

## Repository structure

```text
fraud-detection-mvp/
├── backend/                # FastAPI server + database schema
│   ├── app/
│   │   ├── controllers/    # API routes
│   │   ├── db/             # SQLAlchemy models + DB init
│   │   ├── services/       # Fraud logic and blockchain ledger
│   │   ├── utils/          # hashing helpers
│   │   └── main.py         # FastAPI app entrypoint
│   └── requirements.txt
├── frontend/               # Static UI for registration and transaction checks
│   ├── index.html
│   ├── style.css
│   ├── script.js
│   └── config.js           # deployment API configuration
├── .gitignore
├── docker-compose.yml
├── Dockerfile
├── vercel.json
├── API_REQUESTS.json
├── backend/test_api.py
└── README.md
```

## Core features

- **Device registration** with simulated IMEI hashing
- **Fast-path fraud blocking** on hash mismatch
- **Telecom signals simulation**: screen share, call count
- **Risk scoring** for high-value and new/unused devices
- **Mock blockchain ledger** (append-only JSON audit trail)
- **Frontend dashboard** for quick demos
- **Vercel-ready static frontend** configuration

## Run locally

### Docker (recommended)

```powershell
cd "c:\Users\prabi\Downloads\mvp isb hack\fraud-detection-mvp"
docker-compose up --build
```

Open:
- Frontend: `http://localhost:3000`
- Backend: `http://localhost:8000`
- API docs: `http://localhost:8000/docs`

### Python local

```powershell
cd "c:\Users\prabi\Downloads\mvp isb hack\fraud-detection-mvp\backend"
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Open the frontend in a second terminal:

```powershell
cd "c:\Users\prabi\Downloads\mvp isb hack\fraud-detection-mvp\frontend"
python -m http.server 3000
```

## Frontend deployment on Vercel

The static frontend is ready for Vercel with `vercel.json`.
It serves the `frontend/` folder directly as a modern static site.

If your backend is hosted elsewhere, update `frontend/config.js` with the production URL:

```js
window.API_URL = "https://your-backend-url.com";
```

Then deploy this repository to Vercel.

## API endpoints

- `GET /health`
- `POST /api/device/register`
- `GET /api/device/list/{customer_id}`
- `POST /api/transaction/check`
- `GET /api/transaction/history/{customer_id}`
- `GET /api/blockchain/ledger`
- `GET /api/blockchain/history/{device_hash}`

## Test scenarios

### 1. Register a device

```bash
curl -X POST http://localhost:8000/api/device/register \
  -H "Content-Type: application/json" \
  -d '{
      "customer_id":"CUST001",
      "imei":"111111111111111",
      "email":"demo@example.com",
      "phone":"+15550000000",
      "device_name":"Demo Phone"
  }'
```

### 2. Approve on same device

```bash
curl -X POST http://localhost:8000/api/transaction/check \
  -H "Content-Type: application/json" \
  -d '{
      "customer_id":"CUST001",
      "device_hash":"<device_hash>",
      "amount":1000,
      "screen_share":false,
      "call_count":0
  }'
```

### 3. Block on hash mismatch

```bash
curl -X POST http://localhost:8000/api/transaction/check \
  -H "Content-Type: application/json" \
  -d '{
      "customer_id":"CUST001",
      "device_hash":"0000000000000000000000000000000000000000000000000000000000000000",
      "amount":1000,
      "screen_share":false,
      "call_count":0
  }'
```

### 4. Block on screen share

```bash
curl -X POST http://localhost:8000/api/transaction/check \
  -H "Content-Type: application/json" \
  -d '{
      "customer_id":"CUST001",
      "device_hash":"<device_hash>",
      "amount":1000,
      "screen_share":true,
      "call_count":0
  }'
```

### 5. Step-up on high call volume

```bash
curl -X POST http://localhost:8000/api/transaction/check \
  -H "Content-Type: application/json" \
  -d '{
      "customer_id":"CUST001",
      "device_hash":"<device_hash>",
      "amount":1000,
      "screen_share":false,
      "call_count":8
  }'
```

## Deep testing

Run the backend API test harness:

```powershell
cd "c:\Users\prabi\Downloads\mvp isb hack\fraud-detection-mvp\backend"
py -3.11 .\test_api.py
```

## Notes

- The backend is a FastAPI app with `sqlite` persistence.
- Device hashing is simulated and stored with a unique salt.
- The frontend is a clean blue / white UI suitable for fintech demos.
- The mock blockchain uses an append-only JSON ledger for auditability.

## License

Proprietary hackathon MVP.
