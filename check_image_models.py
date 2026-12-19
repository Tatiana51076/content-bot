import json
import os

import requests

key = os.environ["OPENAI_LIKE_API_KEY"].strip()
base = "https://api.vsellm.ru/v1"
headers = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}

print("== MODELS ==")
try:
    r = requests.get(f"{base}/models", headers=headers, timeout=30)
    print("HTTP", r.status_code)
    if r.status_code == 200:
        ids = [m.get("id") for m in r.json().get("data", [])]
        print("TOTAL", len(ids))
        kw = ("image", "imagen", "flux", "dall", "banana", "gemini", "gpt-image")
        imgs = [i for i in ids if any(k in (i or "").lower() for k in kw)]
        print("IMG_MODELS", json.dumps(imgs[:100], ensure_ascii=False))
    else:
        print(r.text[:500])
except Exception as e:
    print("MODELS_ERR", repr(e))

candidates = [
    "openai/gpt-image-2",
    "google/gemini-3.1-flash-image-preview",
    "vertex_ai/imagen-4.0-ultra-generate-001",
    "openai/gpt-image-1-mini",
]

print("== IMAGE TEST ==")
for model in candidates:
    try:
        payload = {
            "model": model,
            "prompt": "blue delivery truck on white background, simple clean style",
            "size": "1024x1024",
            "n": 1,
        }
        r = requests.post(f"{base}/images/generations", headers=headers, json=payload, timeout=180)
        print("MODEL", model, "HTTP", r.status_code)
        print("BODY", r.text[:400].replace("\n", " "))
    except Exception as e:
        print("MODEL", model, "ERR", repr(e))
