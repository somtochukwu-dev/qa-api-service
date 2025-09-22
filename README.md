# QA API Service

A simple Flask API with two endpoints:
- `POST /users` → Create a user (validates payload)
- `GET /orders` → List orders (simulates flaky service)

## Run locally
```bash
pip install -r requirements.txt
flask run
