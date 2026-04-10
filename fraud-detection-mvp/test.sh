#!/bin/bash
# Test script for fraud detection MVP

API="http://localhost:8000"

echo "🧪 Testing Fraud Detection MVP"
echo "==============================="

# Test 1: Health Check
echo -e "\n✅ Test 1: Health Check"
curl -s $API/health | jq .

# Test 2: Register Device A
echo -e "\n✅ Test 2: Register Device A"
DEVICE_A=$(curl -s -X POST $API/api/device/register \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "CUST001",
    "imei": "111111111111111",
    "email": "user@test.com",
    "phone": "+1234567890",
    "device_name": "Device A"
  }')

echo $DEVICE_A | jq .
HASH_A=$(echo $DEVICE_A | jq -r '.device_hash')

# Test 3: Same Device - Should APPROVE
echo -e "\n✅ Test 3: Same Device → APPROVE"
curl -s -X POST $API/api/transaction/check \
  -H "Content-Type: application/json" \
  -d "{
    \"customer_id\": \"CUST001\",
    \"device_hash\": \"$HASH_A\",
    \"amount\": 1000,
    \"screen_share\": false,
    \"call_count\": 0
  }" | jq .

# Test 4: Different Hash - Should BLOCK
echo -e "\n✅ Test 4: Different Hash → BLOCK"
curl -s -X POST $API/api/transaction/check \
  -H "Content-Type: application/json" \
  -d "{
    \"customer_id\": \"CUST001\",
    \"device_hash\": \"0000000000000000000000000000000000000000000000000000000000000000\",
    \"amount\": 1000,
    \"screen_share\": false,
    \"call_count\": 0
  }" | jq .

# Test 5: Screen Share - Should BLOCK
echo -e "\n✅ Test 5: Screen Share → BLOCK"
curl -s -X POST $API/api/transaction/check \
  -H "Content-Type: application/json" \
  -d "{
    \"customer_id\": \"CUST001\",
    \"device_hash\": \"$HASH_A\",
    \"amount\": 1000,
    \"screen_share\": true,
    \"call_count\": 0
  }" | jq .

# Test 6: High Call Volume - Should STEP_UP
echo -e "\n✅ Test 6: High Call Volume → STEP_UP"
curl -s -X POST $API/api/transaction/check \
  -H "Content-Type: application/json" \
  -d "{
    \"customer_id\": \"CUST001\",
    \"device_hash\": \"$HASH_A\",
    \"amount\": 1000,
    \"screen_share\": false,
    \"call_count\": 10
  }" | jq .

# Test 7: View Transaction History
echo -e "\n✅ Test 7: Transaction History"
curl -s $API/api/transaction/history/CUST001 | jq .

# Test 8: View Blockchain Ledger
echo -e "\n✅ Test 8: Blockchain Ledger"
curl -s $API/api/blockchain/ledger | jq '.entries[-3:]'

echo -e "\n✅ All tests completed!"
