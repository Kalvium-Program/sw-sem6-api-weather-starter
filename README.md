# API practice: weather

Needs Python 3.12 or newer. Everything runs on your laptop; no internet API or key is needed.

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Terminal 1 (leave it running):

```bash
python api_server.py
```

Terminal 2 (activate .venv here too):

```bash
python fetch_weather.py
```
