# DS TUTOR — Smart DS Tutor

**Interactive Data Structures & Algorithms Learning Lab** — 3D visualizer, coding playground, Smart Quiz, games and a Real-World Lab with five complete software systems. Completely offline, plus a FastAPI backend.

🌐 **Live:** https://itxahmar.github.io/DS-TUTOR/
📦 **GitHub:** https://github.com/itxAhmar/DS-TUTOR

| | |
|---|---|
| **Developed by** | Muhammad Ahmar (BSAI-A-25-33) |
| **Degree** | BS Artificial Intelligence (3rd Semester) |
| **Department** | Department of Computer Science |
| **University** | University of Layyah |
| **Project Supervisor** | **Hafiz Muhammad Arshad** |
| **Version** | v5.0.0 |

Built with **vibe coding** — designed and developed with AI assistance, directed, tested and refined by Muhammad Ahmar.

## Demo

![DS TUTOR demo — login, home, playground, Real-World Lab, Hospital, Smart Quiz and About Me](screenshots/demo.gif)

*10-second tour: Login → Home → Playground (3D + execution) → Real-World Lab → Hospital System → Smart Quiz → About Me. Also available as [demo.mp4](screenshots/demo.mp4).*

## Screenshots

| Login | Home |
|---|---|
| ![Login](screenshots/01-login.jpg) | ![Home](screenshots/02-home.jpg) |

| Playground (3D + execution) | Real-World Lab |
|---|---|
| ![Playground](screenshots/03-playground.jpg) | ![Real-World Lab](screenshots/04-realworld.jpg) |

| Hospital System | Smart Quiz |
|---|---|
| ![Hospital](screenshots/05-hospital.jpg) | ![Smart Quiz](screenshots/06-quiz.jpg) |

![About Me](screenshots/07-about.jpg)

## Project Structure

```
DS-TUTOR/
├── index.html              # GitHub Pages entry → opens live/
├── live/                   # Live version: standalone HTML app (offline)
│   ├── index.html
│   └── assets/             # images, Three.js, PDF.js, fonts (all local)
├── frontend/               # Frontend app (same complete offline app)
│   ├── index.html
│   └── assets/
├── backend/                # FastAPI backend (optional API companion)
│   ├── app/
│   │   ├── main.py         # API routes: health, algorithms, quiz, records
│   │   └── algorithms.py   # search / sort / stack / queue / BST / graph
│   ├── tests/test_api.py   # API tests
│   └── requirements.txt
├── screenshots/            # README/report screenshots
├── docs/                   # FEATURES.md, API.md
├── DS_TUTOR_Report.docx    # 6-page professional project report
├── run.bat / run.sh / run.command
├── LICENSE · NOTICE · VERSION · CHANGELOG.md
└── README.md
```

## Architecture

```mermaid
flowchart LR
    U[Student / Teacher] --> L[live/ — Live HTML version<br/>GitHub Pages, offline]
    U --> F[frontend/ — Offline web app<br/>3D · Quiz · Real-World Lab]
    F -. optional .-> B[backend/ — FastAPI<br/>Algorithm APIs · Quiz records]
    B --> DB[(SQLite)]
    F --> LS[(Browser localStorage)]
```

- **Live version (`live/`)** — the standalone HTML version, exactly what runs on GitHub Pages. Open `live/index.html` and everything works offline: 3D, images, fonts, PDF import.
- **Frontend (`frontend/`)** — the same complete app as the project frontend.
- **Backend (`backend/`)** — optional FastAPI service: algorithm APIs with step traces, Smart Quiz results and records stored in SQLite. The frontend does not need it to run.

## Features

- **5 themes** — Liquid, White Glass, Dark Glass, Ocean Blue, Sunset Warm (half-moon button, top-right everywhere)
- **3D Visualizer** — data structures in 3D, drag to rotate, Rotate/Stop button
- **Coding Playground** — run Python examples with live 3D, execution line-by-line and step-by-step panel
- **Data Lab & Algorithms** — searching, sorting, stack, queue, trees, graphs, hashing with complexity graphs
- **Smart Quiz** — teacher builder, CSV/PDF import, timed student player, auto-grading, analytics
- **Real-World Lab** — Hospital, Citizen Services, School ERP, Smart Traffic, Inventory & Business; each opens as its own premium software window with White/Dark Glass themes
- **Games & Assignments**, Teacher VIP Dashboard
- **About Me** and **Meet the Developer**, Project Supervisor **Hafiz Muhammad Arshad**
- **Completely offline** — no CDN; Three.js, PDF.js, fonts and ultra-HD images are local

## Setup & Run

### Windows
1. **Live/Frontend only (offline):** double-click `live\index.html` — done. Or double-click `run.bat`.
2. **Full-stack:** install Python 3.11+, then:
   ```bat
   cd backend
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   uvicorn app.main:app --host 127.0.0.1 --port 8000
   ```
   API docs: http://127.0.0.1:8000/docs — then open `frontend\index.html`.

### macOS
1. **Live/Frontend only (offline):** double-click `live/index.html`, or `./run.command`.
2. **Full-stack:**
   ```bash
   cd backend && python3 -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   uvicorn app.main:app --host 127.0.0.1 --port 8000
   ```

### Linux
1. **Live/Frontend only (offline):** open `live/index.html`, or `./run.sh`.
2. **Full-stack:**
   ```bash
   cd backend && python3 -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   uvicorn app.main:app --host 127.0.0.1 --port 8000
   ```

`run.bat` / `run.sh` / `run.command` start the backend if Python + dependencies are available and open the frontend; if not, they open the offline frontend directly.

## Backend Tests

```bash
cd backend
pip install -r requirements.txt pytest httpx
python -m pytest tests -q
```

## Report

`DS_TUTOR_Report.docx` — 6-page professional report with cover, supervisor page and captioned screenshots.

## License

MIT © Muhammad Ahmar. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
