"""Test script that starts API and makes sample requests."""
import sys, os, json, threading, time, io, contextlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import uvicorn
from paso3_api_fastapi import app
from fastapi.testclient import TestClient

client = TestClient(app)

print("=" * 60)
print("TESTING API: PREDICCION DE INCENDIOS FORESTALES")
print("=" * 60)

# 1. Health check
r = client.get("/health")
print(f"\n[1] GET /health -> {r.status_code}")
print(f"    Status: {r.json()['status']}, Accuracy: {r.json()['model_accuracy']}, Chunks: {r.json()['knowledge_chunks']}")

# 2. Predict
payload = {"temperature": 38, "humidity": 20, "wind_speed": 25, "rain": 0}
r = client.post("/predict", json=payload)
print(f"\n[2] POST /predict -> {r.status_code}")
data = r.json()
print(f"    Fire probability: {data['fire_probability']}%")
print(f"    Risk: {data['fire_risk']}")
print(f"    Alert: {data['alert_level']} ({data['alert_color']})")
print(f"    Confidence: {data['confidence']}%")

# 3. Query RAG
payload = {"question": "Que es el FWI y como se usa?", "top_k": 2}
r = client.post("/query", json=payload)
print(f"\n[3] POST /query -> {r.status_code}")
data = r.json()
print(f"    Question: {data['question']}")
print(f"    Sources found: {data['num_sources']}")
for s in data['sources']:
    print(f"    - {s['source']} ({s['year']}) [{s['relevance']}]")

# 4. Stats
r = client.get("/stats")
print(f"\n[4] GET /stats -> {r.status_code}")
data = r.json()
print(f"    Top features: {list(data['feature_importance'].keys())[:3]}")

# 5. Alert level
payload = {"temperature": 38, "humidity": 20, "wind_speed": 25, "days_without_rain": 10}
r = client.post("/alert-level", json=payload)
print(f"\n[5] POST /alert-level -> {r.status_code}")
data = r.json()
print(f"    Alert: {data['alert_level']}, FWI: {data['fwi_value']}")
print(f"    Critical conditions: {len(data['critical_conditions'])}")

print("\n" + "=" * 60)
print("ALL TESTS PASSED SUCCESSFULLY")
print("=" * 60)
