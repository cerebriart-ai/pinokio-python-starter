# Pinokio + Python Starter

A tiny FastAPI web app that installs and runs through Pinokio:
- `install.json` creates a virtual environment, installs deps, and prompts you to start.
- `start.json` launches Uvicorn and opens the app in your browser.

## Files
- `app.py` — FastAPI app with `/` and `/hello?name=...` endpoints
- `requirements.txt` — Python dependencies
- `install.json` — Pinokio install steps (venv + pip install)
- `start.json` — Pinokio start steps (run server, capture URL, open browser)

## How to use with Pinokio
1. Put these files in a **public GitHub repo**.
2. In Pinokio, choose **Install from URL** and paste your repo URL.
3. Click **Install**, then **Start**. Your browser will open to the running app.
