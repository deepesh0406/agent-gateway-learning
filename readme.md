# Agent Gateway Learning

This repo is my learning log for building a Zero-Trust Agent Gateway, starting with Python basics. So far it has a small notes API built with FastAPI. The gateway and MCP work come later.

## Run the API

You need Git and Python 3.11 or newer.

1. Clone the repo and go into it:

   ```bash
   git clone https://github.com/deepesh0406/agent-gateway-learning.git
   cd agent-gateway-learning
   ```

2. Create and activate a virtual environment.

   macOS or Linux:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   Windows (PowerShell):

   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Install the packages:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Start the API:

   ```bash
   fastapi dev main.py
   ```

5. Open http://127.0.0.1:8000/docs in a browser. To try a route, open it, click **Try it out**, then **Execute**.

Press Ctrl+C in the terminal to stop the API. The address http://127.0.0.1:8000/ on its own returns 404, because there is no route for it.

## Routes

| Method | Path | What it does | Success | Errors |
| --- | --- | --- | --- | --- |
| GET | `/notes` | List all notes | 200 | |
| GET | `/notes/{note_id}` | Get one note | 200 | 404 if it does not exist |
| POST | `/notes` | Add a note | 201 | 422 if a field is missing or has the wrong type |
| DELETE | `/notes/{note_id}` | Delete a note | 200 | 404 if it does not exist |

`POST /notes` needs a JSON body with both fields:

```json
{"title": "Gym", "content": "Leg day"}
```

Current limits:

- Only `title` is saved. `content` is required but not stored yet.
- Notes live in memory, so a restart brings back the two starting notes.
- There is no login or permission check yet.

## What each day covers

| Day | Topic | File |
| --- | --- | --- |
| 1 | Git and GitHub | |
| 2 | Python classes and a notes app in memory | `notes.py` |
| 3 | Sync and async code | `sync_demo.py`, `async_demo.py` |
| 4 | HTTP basics, 401 and 403 | |
| 5 | Notes API with FastAPI | `main.py` |

Run the Day 2 and 3 files with Python, for example `python async_demo.py`. My notes for each day are in [learning.md](learning.md).
