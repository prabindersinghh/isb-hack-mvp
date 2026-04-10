👋 START HERE

# ⚡ FRAUD DETECTION MVP - GETTING STARTED

## 🎯 YOUR MISSION (If you accept it!)

1. **Download** this folder (already done ✓)
2. **Start** the project  
3. **Test** the 5 scenarios
4. **Demo** to investors

---

## 🚀 FASTEST WAY TO RUN (2 minutes)

### Prerequisites Check
- ✅ Have Docker installed? → Use **Option A** (easiest)
- ✅ Have Python 3.11+? → Use **Option B**
- ❌ Neither? → Install Docker: https://docker.com/products/docker-desktop

### Option A: Docker (One Command!)
```bash
# In terminal, navigate to this folder:
cd fraud-detection-mvp

# Run this command:
docker-compose up --build

# Wait ~30 seconds for "Uvicorn running on http://0.0.0.0:8000"

# Open browser:
# Frontend: http://localhost:3000
# Docs: http://localhost:8000/docs
```

### Option B: Local Python
```bash
# Terminal 1 - Backend:
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload

# Terminal 2 - Frontend:
cd frontend
python -m http.server 3000

# Open: http://localhost:3000
```

---

## ✅ 5 TEST SCENARIOS

Once running, test these 5 scenarios to prove fraud blocking works:

### Scenario 1: Register Device
1. Go to Frontend (http://localhost:3000)
2. Click "Register Device" tab
3. Fill form:
   - Customer ID: CUST001
   - IMEI: 111111111111111
   - Email: test@example.com
   - Phone: +1234567890
   - Device Name: iPhone 15
4. Click "Register Device"
5. **SAVE the `device_hash`** from response

### Scenario 2: APPROVE (Same Device)
1. Go to "Check Transaction" tab
2. Paste the `device_hash` from above
3. Amount: 1000
4. Screen Share: OFF
5. Call Count: 0
6. Click "Check Transaction"
7. **Expected**: APPROVE ✅, Risk Score: 0

### Scenario 3: BLOCK (Hash Mismatch - THE KEY DEMO!)
1. Same form as Scenario 2
2. Change device_hash to: `0000000000000000000000000000000000000000000000000000000000000000`
3. Click "Check Transaction"
4. **Expected**: BLOCK ❌, Reason: HASH_MISMATCH, Risk: 400
5. **THIS IS THE FRAUD BLOCKING BEFORE OTP** 🚨

### Scenario 4: BLOCK (Screen Share)
1. Same form, use ORIGINAL hash
2. Set Screen Share: ON
3. Click "Check Transaction"
4. **Expected**: BLOCK ❌, Reason: SCREEN_SHARE_DETECTED

### Scenario 5: STEP_UP (High Call Volume)
1. Same form, use ORIGINAL hash
2. Set Call Count: 8 (> threshold of 5)
3. Click "Check Transaction"
4. **Expected**: STEP_UP ⚠️, Reason: ABNORMAL_CALL_VOLUME

---

## 📂 PROJECT STRUCTURE

```
fraud-detection-mvp/
├── ✅ QUICKSTART.md          ← Start here after reading this!
├── ✅ README.md              ← Full technical docs
├── ✅ DELIVERY_SUMMARY.md    ← What's included
├── ✅ IMPLEMENTATION_CHECKLIST.md ← What was built
│
├── 🔧 backend/              ← FastAPI backend
│   └── app/
│       ├── main.py          ← FastAPI app
│       ├── config.py        ← Settings
│       ├── services/        ← Business logic
│       ├── controllers/     ← API routes
│       ├── db/              ← Database
│       └── utils/           ← Utilities
│
├── 🎨 frontend/             ← React-like SPA
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── 🐳 Dockerfile
├── 🐳 docker-compose.yml    ← Everything in one file
├── 🌐 nginx.conf
│
└── 🧪 Testing
    ├── test.sh
    ├── test.bat
    └── API_REQUESTS.json
```

---

## 🔑 KEY FILES TO UNDERSTAND

### If you want to understand the FRAUD LOGIC:
👉 `backend/app/services/fraud_detection_service.py` (117 lines)
- Contains all 3-path fraud detection
- Easy to read with comments
- This is where HASH_MISMATCH blocking happens

### If you want to modify API endpoints:
👉 `backend/app/controllers/transaction_controller.py` (main endpoint)
👉 `backend/app/controllers/device_controller.py` (registration)

### If you want to modify database:
👉 `backend/app/db/database.py` (SQLAlchemy models)

### If you want to modify frontend:
👉 `frontend/index.html` (structure)
👉 `frontend/style.css` (styling)
👉 `frontend/script.js` (API calls)

---

## 📊 WHAT GETS CREATED

When you run the app:
- `fraud_detection.db` - SQLite database (auto-created)
- `blockchain_ledger.json` - Immutable blockchain log (auto-created)

These files persist between runs, so your data is saved.

---

## 🚨 COMMON ISSUES & FIXES

### "Port 8000 already in use"
```bash
# Find what's using port 8000:
# macOS/Linux:
lsof -i :8000 | grep LISTEN

# Windows:
netstat -ano | findstr :8000

# Kill the process (use PID from above):
kill -9 <PID>  # macOS/Linux
taskkill /PID <PID> /F  # Windows
```

### "ModuleNotFoundError: No module named fastapi"
```bash
cd backend
pip install -r requirements.txt
```

### "Cannot connect to http://localhost:8000"
- Check Docker is running
- Wait 10 seconds after docker-compose up
- Check for error messages in terminal

### "Database is locked"
```bash
# Delete old database and restart:
rm fraud_detection.db
# Re-run docker-compose up
```

---

## 📡 API URLs

| Interface | URL |
|-----------|-----|
| Frontend Dashboard | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| Interactive Docs | http://localhost:8000/docs |
| ReDoc Docs | http://localhost:8000/redoc |
| Health Check | http://localhost:8000/health |

---

## 🎯 DEMO FLOW (For Investors)

**"Let me show you how we block fraud BEFORE OTP"**

1. ✅ **Show Device Registration**
   - Register a device
   - Show device_hash is stored

2. ✅ **Show APPROVE Path**
   - Same device → Transaction APPROVED

3. ✅ **Show BLOCK Path (Main Demo!)**
   - Different device hash → Transaction BLOCKED
   - "This is a hacker trying to use a stolen device"
   - "We block it BEFORE OTP ever runs"

4. ✅ **Show Blockchain**
   - Click "Blockchain Ledger" tab
   - Show immutable append-only log
   - "Each fraud alert is permanently logged"

5. ✅ **Summary**
   - "Hash mismatch = SIM swap fraud detected"
   - "Blocked in <80ms"
   - "Ready to scale to real blockchain"

---

## 📚 DOCUMENTATION MAP

1. **THIS FILE** ← You are here
   - Quick overview & getting started

2. **QUICKSTART.md**
   - Detailed setup instructions
   - All test scenarios with commands
   - Troubleshooting

3. **README.md**
   - Complete technical documentation
   - Architecture explanation
   - Database schema details

4. **DELIVERY_SUMMARY.md**
   - What was built
   - Tech stack
   - Extensibility notes

5. **IMPLEMENTATION_CHECKLIST.md**
   - Feature checklist
   - What's included

---

## 💪 DO THIS FIRST

```bash
# 1. Navigate to folder
cd c:\Users\prabi\Downloads\mvp\ isb\ hack\fraud-detection-mvp

# 2. Start the app
docker-compose up --build

# 3. Open browser
# Frontend: http://localhost:3000

# 4. Register device (Scenario 1)

# 5. Test APPROVE (Scenario 2)

# 6. Test BLOCK with different hash (Scenario 3) ← STAR OF THE SHOW

# 7. Show blockchain ledger as proof

# DONE! Ready to demo ✨
```

---

## 🎓 ARCHITECTURE IN 30 SECONDS

```
User Transaction
         ↓
Device Hash Provided
         ↓
    [FAST PATH CHECK]
Hash == Stored Hash?
    ↙           ↘
   YES           NO
    ↓             ↓
[Continue]    [BLOCK!]
Telecom         ↓
Signals?    Return:
    ↓      Decision: BLOCK
Risk       Reason: HASH_MISMATCH
Score      Risk: 400/500
    ↓
APPROVE / BLOCK / STEP_UP
    ↓
Log to Blockchain
```

---

## ✨ YOU HAVE EVERYTHING YOU NEED

This is a **complete, working MVP** with:
- ✅ Backend API (FastAPI)
- ✅ Frontend (HTML/CSS/JS)
- ✅ Database (SQLite with schema)
- ✅ Mock Blockchain (immutable ledger)
- ✅ 3-Path Fraud Detection
- ✅ Docker setup (one command)
- ✅ Complete documentation
- ✅ Test scenarios

Just run it and demo it! 🚀

---

## ❓ NEED HELP?

1. Read QUICKSTART.md (detailed setup)
2. Check README.md (technical details)
3. Look at test scenarios (copy-paste commands)
4. Check troubleshooting section above

---

## 🎉 NEXT STEPS

Once working:
1. Demo to your team ✓
2. Get investor feedback ✓
3. Plan production upgrades:
   - Real blockchain
   - ML models
   - Real telecom APIs
   - Cloud deployment

---

**Let's go! 🚀**

Questions? Everything is documented. Read QUICKSTART.md next!
