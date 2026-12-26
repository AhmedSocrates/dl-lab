# DL Lab
 
DL Lab is an interactive website for learning deep learning. It connects the math, the physics and the code behind each concept, so you can see it, change it and break it, not just read about it.
 
Most resources are either courses (videos and quizzes) or isolated demos. DL Lab aims to link them into one experience, with learning paths for computer vision, NLP, generative models and 3D vision.
 
> **Status: early development.** The Angular and Django projects are set up. The features below are planned and not built yet.
 
## Roadmap
 
- [ ] **1. Knowledge map:** concept pages linked by their prerequisites
- [ ] **2. API, accounts and progress:** login, learning paths and progress tracking
- [ ] **3. Optimizer physics playground:** optimizers moving across a 3D loss landscape, with mass, friction and temperature
- [ ] **4. Experiment lab:** small training runs with live loss curves
 
Later ideas include linked equations, code and visuals, a gradient flow debugger, debugging puzzles, and interactive pages for papers such as ResNet, Transformer, DDPM and NeRF.
 
## Tech stack
 
| Layer | Technology |
|---|---|
| Frontend | Angular 22, Tailwind CSS (no server-side rendering) |
| Backend | Django 6.1, Django REST Framework |
| Database | SQLite for now, PostgreSQL planned |
| Planned | three.js, D3, Celery, Redis, Django Channels, ONNX Runtime Web |
 
## Project structure
 
```text
dl-lab/
├── backend/
│   ├── config/        Django settings and URLs
│   ├── accounts/      Users
│   ├── curriculum/    Concepts, prerequisites and learning paths
│   └── progress/      Each user's learning progress
└── frontend/          Angular app
```
 
The three Django apps are empty for now. The descriptions show what each one will hold.
 
## Getting started
 
You need Git, Python 3.13 or newer, and Node.js 24. The commands below are for Windows PowerShell.
 
### 1. Backend
 
From the `dl-lab` folder:
 
```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```
 
On macOS or Linux, activate with `source .venv/bin/activate` and copy with `cp .env.example .env`.
 
Generate a secret key:
 
```powershell
python -c "import secrets; print(secrets.token_urlsafe(50))"
```
 
Open `backend/.env`, paste the key as `SECRET_KEY`, and set `DEBUG=True` for local development. Then start the server:
 
```powershell
python manage.py runserver
```
 
The backend runs at http://localhost:8000.
 
> **Don't run `migrate` yet.** The custom user model has to be added before the first migration. Until then, Django's warning about unapplied migrations is expected.
 
### 2. Frontend
 
In a second terminal, from the `dl-lab` folder:
 
```powershell
cd frontend
npm ci
npm start
```
 
The frontend runs at http://localhost:4200.
 
## Environment variables
 
These go in `backend/.env`, which must never be committed.
 
| Variable | Required | Description |
|---|---|---|
| `SECRET_KEY` | Yes | Django's signing key. Use a different one in each environment. |
| `DEBUG` | No | `True` for local development. Defaults to `False`. |
 
## Running tests
 
Backend, from `backend/` with the virtual environment active:
 
```powershell
python manage.py test
```
 
Frontend, from `frontend/`:
 
```powershell
npm test
```
 