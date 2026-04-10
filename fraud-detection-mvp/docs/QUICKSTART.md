# Quick Start Guide

## 1️⃣ Prerequisites Installed?
- Python 3.11+ or Docker
- pip (if using local setup)

## 2️⃣ Choose Deployment Method

### A. Docker (Easiest - Recommended)

```bash
# Navigate to project root
cd fraud-detection-mvp

# Build and run
docker-compose up --build

# Access:
# Frontend: http://localhost:3000
# API: http://localhost:8000
# Docs: http://localhost:8000/docs
```

Wait for message: `Uvicorn running on http://0.0.0.0:8000`

### B. Local Setup (macOS/Linux)

```bash
# Backend
cd fraud-detection-mvp/backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload

# Open new terminal - Frontend
cd fraud-detection-mvp/frontend
python -m http.server 3000
```

### C. Local Setup (Windows)

```bash
# Backend
cd fraud-detection-mvp\backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload

# PowerShell/CMD - Frontend
cd fraud-detection-mvp\frontend
python -m http.server 3000
```

## 3️⃣ Test Scenarios

### Using Frontend Dashboard
1. Go to http://localhost:3000
2. **Register Device** tab → Fill & Submit
3. Copy the `device_hash` from response
4. **Check Transaction** tab → Paste hash & test different scenarios
5. Try scenarios: APPROVE, BLOCK, STEP_UP

### Using API (cURL/Postman)

**Scenario 1: Register Device**
```bash
curl -X POST http://localhost:8000/api/device/register \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "CUST001",
    "imei": "123456789012345",
    "email": "test@example.com",
    "phone": "+1234567890",
    "device_name": "iPhone 15"
  }'
```

**Scenario 2: Check Transaction (APPROVE)**
```bash
curl -X POST http://localhost:8000/api/transaction/check \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "CUST001",
    "device_hash": "PASTE_HASH_FROM_ABOVE",
    "amount": 1000,
    "screen_share": false,
    "call_count": 0
  }'
# Expected: APPROVE, Risk: 0
```

**Scenario 3: Check Transaction (BLOCK - Different Hash)**
```bash
curl -X POST http://localhost:8000/api/transaction/check \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "CUST001",
    "device_hash": "0000000000000000000000000000000000000000000000000000000000000000",
    "amount": 1000,
    "screen_share": false,
    "call_count": 0
  }'
# Expected: BLOCK, Risk: 400, Reason: HASH_MISMATCH
```

**Scenario 4: Check Transaction (BLOCK - Screen Share)**
```bash
curl -X POST http://localhost:8000/api/transaction/check \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "CUST001",
    "device_hash": "PASTE_HASH_FROM_ABOVE",
    "amount": 1000,
    "screen_share": true,
    "call_count": 0
  }'
# Expected: BLOCK, Risk: 350, Reason: SCREEN_SHARE_DETECTED
```

**Scenario 5: Check Transaction (STEP_UP - High Call Volume)**
```bash
curl -X POST http://localhost:8000/api/transaction/check \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "CUST001",
    "device_hash": "PASTE_HASH_FROM_ABOVE",
    "amount": 1000,
    "screen_share": false,
    "call_count": 8
  }'
# Expected: STEP_UP, Risk: 200, Reason: ABNORMAL_CALL_VOLUME
```

## 4️⃣ View Results

**API Docs**: http://localhost:8000/docs (Interactive Swagger UI)

**Transaction History**:
```bash
curl http://localhost:8000/api/transaction/history/CUST001
```

**Blockchain Ledger**:
```bash
curl http://localhost:8000/api/blockchain/ledger
```

## 5️⃣ Common Issues

### Port Already in Use
```bash
# Find & kill process on port 8000
# macOS/Linux:
lsof -i :8000 | grep LISTEN | awk '{print $2}' | xargs kill -9

# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### Database Lock Error
```bash
# Remove old database
rm fraud_detection.db
# Re-run application
```

### CORS Issues
Check `ALLOWED_ORIGINS` in `app/config.py` - should allow `localhost:3000`

## ✅ Verify Installation

Everything working if you see:

```
✅ Frontend loads at http://localhost:3000
✅ API responds at http://localhost:8000/health
✅ Interactive docs at http://localhost:8000/docs
✅ Can register device and get device_hash
✅ Transactions show APPROVE/BLOCK/STEP_UP decisions
```

## 📊 Key Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/health` | GET | Health check |
| `/api/device/register` | POST | Register device (generates hash) |
| `/api/device/list/{customer_id}` | GET | List devices |
| `/api/transaction/check` | POST | **MAIN**: 3-path fraud detection |
| `/api/transaction/history/{customer_id}` | GET | View transactions |
| `/api/blockchain/ledger` | GET | View immutable ledger |
| `/api/blockchain/history/{device_hash}` | GET | Device blockchain history |

## 🚀 Next Build Steps

1. Integrate real blockchain (Hyperledger Fabric, Polygon)
2. Add trained ML model for fraud scoring
3. Connect real telecom provider APIs
4. Deploy to cloud (AWS, GCP, Azure)
5. Add SMS/Email notifications
6. Scale to production

---

**✨ MVP Ready for Demo!**
