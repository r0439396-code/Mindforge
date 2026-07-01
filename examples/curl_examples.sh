#!/bin/bash

API="http://localhost:5000/api"

echo "=== MindForge API Examples ==="

echo "\n1. Health Check"
curl -X GET "$API/health"

echo "\n\n2. Chat API"
curl -X POST "$API/chat" -H "Content-Type: application/json" -d '{"message": "Hello!"}'

echo "\n\n3. Classification"
curl -X POST "$API/classify" -H "Content-Type: application/json" -d '{"text": "Amazing!"}'

echo "\n\n4. Prediction"
curl -X POST "$API/predict" -H "Content-Type: application/json" -d '{"data": [1, 2, 3]}'

echo "\n\n=== Complete ==="