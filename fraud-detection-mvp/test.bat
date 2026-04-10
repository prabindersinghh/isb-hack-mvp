# Test script for fraud detection MVP

@echo off
setlocal enabledelayedexpansion

set API=http://localhost:8000

echo.
echo ======= Testing Fraud Detection MVP =======
echo.

REM Test 1: Health Check
echo Test 1: Health Check
curl -s %API%/health

REM Test 2: Register Device A
echo.
echo Test 2: Register Device A
for /f %%A in ('curl -s -X POST %API%/api/device/register -H "Content-Type: application/json" -d "{\\"customer_id\\": \\"CUST001\\", \\"imei\\": \\"111111111111111\\", \\"email\\": \\"user@test.com\\", \\"phone\\": \\"+1234567890\\", \\"device_name\\": \\"Device A\\"}" ^| find "device_hash"') do set RESPONSE=%%A

echo !RESPONSE!
for /f %%B in ('echo !RESPONSE! ^| find /v "device_hash"') do set HASH_A=%%B

REM Test 3: Same Device - APPROVE
echo.
echo Test 3: Same Device - APPROVE
curl -s -X POST %API%/api/transaction/check -H "Content-Type: application/json" -d "{\\"customer_id\\": \\"CUST001\\", \\"device_hash\\": \\"!HASH_A!\\", \\"amount\\": 1000, \\"screen_share\\": false, \\"call_count\\": 0}"

REM Test 4: Different Hash - BLOCK
echo.
echo Test 4: Different Hash - BLOCK
curl -s -X POST %API%/api/transaction/check -H "Content-Type: application/json" -d "{\\"customer_id\\": \\"CUST001\\", \\"device_hash\\": \\"0000000000000000000000000000000000000000000000000000000000000000\\", \\"amount\\": 1000, \\"screen_share\\": false, \\"call_count\\": 0}"

REM Test 5: Screen Share - BLOCK
echo.
echo Test 5: Screen Share - BLOCK
curl -s -X POST %API%/api/transaction/check -H "Content-Type: application/json" -d "{\\"customer_id\\": \\"CUST001\\", \\"device_hash\\": \\"!HASH_A!\\", \\"amount\\": 1000, \\"screen_share\\": true, \\"call_count\\": 0}"

REM Test 6: High Call Volume - STEP_UP
echo.
echo Test 6: High Call Volume - STEP_UP
curl -s -X POST %API%/api/transaction/check -H "Content-Type: application/json" -d "{\\"customer_id\\": \\"CUST001\\", \\"device_hash\\": \\"!HASH_A!\\", \\"amount\\": 1000, \\"screen_share\\": false, \\"call_count\\": 10}"

REM Test 7: Transaction History
echo.
echo Test 7: Transaction History
curl -s %API%/api/transaction/history/CUST001

REM Test 8: Blockchain Ledger
echo.
echo Test 8: Blockchain Ledger
curl -s %API%/api/blockchain/ledger

echo.
echo ===== All tests completed! =====
