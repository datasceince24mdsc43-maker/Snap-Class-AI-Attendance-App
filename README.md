<div align="center">

# 📸 SnapClass — AI-Powered Attendance System

**Take attendance with a photo or your voice.**

Face recognition + voice recognition for faster, smarter classroom attendance.

[Live App](https://snapclass.streamlit.app/) · [Report a Bug](https://github.com/<your-username>/snapclass/issues) · [Request a Feature](https://github.com/<your-username>/snapclass/issues)

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B)
![Flask](https://img.shields.io/badge/Flask-Landing_Page-black)
![Supabase](https://img.shields.io/badge/Supabase-Database-3ECF8E)
![License](https://img.shields.io/badge/License-MIT-green)

</div>

---

## 📑 Table of Contents

1. [Overview](#-overview)
2. [Project Structure](#-project-structure)
3. [Part 1 — SnapClass App (Streamlit)](#-part-1--snapclass-app-streamlit)
   - [Features](#features)
   - [How It Works](#how-it-works)
   - [Tech Stack](#tech-stack)
   - [Setup & Run](#setup--run)
   - [Usage](#usage)
4. [Part 2 — Landing Page (Flask)](#-part-2--landing-page-flask)
5. [Privacy & Security](#-privacy--security)
6. [Known Limitations & Roadmap](#-known-limitations--roadmap)
7. [Contributing](#-contributing)
8. [License](#-license)
9. [Acknowledgements](#-acknowledgements)

---

## 🔎 Overview

SnapClass makes classroom attendance fast and effortless. Teachers mark attendance by snapping classroom photos or recording students saying "I am present". Students log in with FaceID, enroll in subjects with a code or QR, and track their own attendance.

The project has two parts:

| Part | What it is | Stack |
|------|-----------|-------|
| **App** | The attendance system used by teachers and students | Streamlit, dlib, Resemblyzer, Supabase |
| **Landing Page** | Website that explains the product and walks users through it | Flask, deployed on Vercel |

---

## 🗂️ Project Structure

```
snapclass/
├── app/                                # Part 1 — Streamlit app
│   ├── app.py                          # Entry point & routing
│   ├── requirements.txt
│   └── src/
│       ├── screens/
│       │   ├── home_screen.py          # Role selection (Student / Teacher)
│       │   ├── student_screen.py       # FaceID login, registration, dashboard
│       │   └── teacher_screen.py       # Auth, attendance, subjects, records
│       ├── components/
│       │   ├── header.py / footer.py
│       │   ├── subject_card.py
│       │   ├── dialog_add_photo.py
│       │   ├── dialog_attendance_results.py
│       │   ├── dialog_auto_enroll.py
│       │   ├── dialog_create_subject.py
│       │   ├── dialog_enroll.py
│       │   ├── dialog_no_students_enroll.py
│       │   ├── dialog_share_subject.py
│       │   ├── dialog_voice_attendance.py
│       │   └── dialog_voice_registration.py
│       ├── pipelines/
│       │   ├── face_pipeline.py        # Detection, embeddings, SVM classifier
│       │   └── voice_pipeline.py       # Voice embeddings & speaker matching
│       ├── database/
│       │   ├── config.py               # Supabase client
│       │   └── db.py                   # Queries
│       └── ui/
│           └── base_layout.py          # Global styling
│
└── landing-page/                       # Part 2 — Flask site
    ├── app.py
    ├── requirements.txt
    ├── vercel.json
    ├── templates/index.html
    └── static/
        ├── css/style.css
        ├── js/script.js
        └── img/                        # Logos & demo screenshots
```

> If you keep the app and landing page in separate repositories, split this README accordingly: Part 1 goes with the app and Part 2 with the landing page.

---

# 🎓 Part 1 — SnapClass App (Streamlit)

## Features

### 👩‍🏫 Teacher Portal
- **Secure login & registration** with bcrypt-hashed passwords
- **AI Face Attendance** — capture or upload multiple classroom photos; every enrolled student detected across the photos is marked present
- **Voice Attendance** — record classroom audio and identify students by their voiceprint
- **Review before saving** — confirm or discard results before they are written to the database
- **Manage Subjects** — create subjects (code, name, section) and see student and class counts
- **Share Class Link** — generate a join link and QR code for instant enrollment
- **Attendance Records** — session-wise summaries (present / total)

### 🎓 Student Portal
- **FaceID login** — no password needed
- **Auto-registration** for new faces, with optional voice enrollment
- **Enroll in subjects** via code, shared link or QR code
- **Voice registration** — register or update your voiceprint any time
- **Dashboard** — enrolled subjects with total classes and classes attended
- **Unenroll** from subjects

## How It Works

### Face Recognition
1. Faces are detected with **dlib's** frontal face detector.
2. 128-dimensional embeddings are computed with dlib's face recognition model (`face_recognition_models`).
3. A linear **SVM classifier** is trained on all registered students' embeddings.
4. A prediction is accepted only if the Euclidean distance to the student's stored embedding is within `0.6`, which reduces false positives.

### Voice Recognition
1. Audio is loaded and resampled to 16 kHz with **librosa**.
2. Classroom recordings are split into speech segments by silence detection.
3. Each segment is embedded with **Resemblyzer's VoiceEncoder**.
4. Embeddings are matched against enrolled voiceprints using a similarity threshold of `0.65`.

## Tech Stack

| Area | Technology |
|------|-----------|
| App framework | [Streamlit](https://streamlit.io/) |
| Face recognition | dlib, face_recognition_models, scikit-learn (SVM) |
| Voice recognition | Resemblyzer, librosa, webrtcvad |
| Database | [Supabase](https://supabase.com/) (PostgreSQL) |
| Auth | bcrypt |
| QR codes | segno |
| Data | NumPy, pandas, Pillow |

## Setup & Run

**Prerequisites:** Python 3.10+, a [Supabase](https://supabase.com/) project, and a webcam and microphone.

**1. Clone and install**
```bash
git clone https://github.com/<your-username>/snapclass.git
cd snapclass/app

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

**2. Create the Supabase tables**

| Table | Columns |
|-------|---------|
| `teachers` | `teacher_id` (PK), `username` (unique), `password`, `name` |
| `students` | `student_id` (PK), `name`, `face_embedding` (JSON/array), `voice_embedding` (JSON/array) |
| `subjects` | `subject_id` (PK), `subject_code`, `name`, `section`, `teacher_id` (FK → teachers) |
| `subject_students` | `student_id` (FK), `subject_id` (FK) |
| `attendance_logs` | `student_id` (FK), `subject_id` (FK), `timestamp`, `is_present` (bool) |

**3. Add your credentials**

`src/database/config.py`:
```python
import streamlit as st
from supabase import create_client

supabase = create_client(
    st.secrets["SUPABASE_URL"],
    st.secrets["SUPABASE_KEY"],
)
```

`.streamlit/secrets.toml`:
```toml
SUPABASE_URL = "your-supabase-url"
SUPABASE_KEY = "your-supabase-anon-or-service-key"
```

> ⚠️ **Never commit your secrets file.** Add `.streamlit/secrets.toml` to `.gitignore`.

**4. Run**
```bash
streamlit run app.py
```

## Usage

**Teachers**
1. Register an account, then log in.
2. **Manage Subject** → create a subject and share its code or QR with students.
3. **Take Attendance** → pick a subject, add classroom photos (or use voice attendance) and run the analysis.
4. Review the results and click **Confirm & Save**.
5. View past sessions under **Attendance Records**.

**Students**
1. Open the Student Portal and look into the camera. New faces are prompted to register (name + optional voice sample).
2. Enroll in subjects with a code or by scanning the teacher's QR code.
3. Optionally register your voice for voice-based attendance.
4. Track your attendance on the dashboard.

---

# 🌐 Part 2 — Landing Page (Flask)

A lightweight website that explains SnapClass and walks teachers and students through the app. It is built with **Flask** and deployed on **Vercel**.

## What's on the Page

- **Hero** with a "Start AI Attendance" button that opens the app
- **Innovative Features** — AI face analysis, sequential voice ID, QR-driven roster
- **The Teacher's Journey** — 6 steps with screenshots: login, dashboard, course management, FaceID attendance, Voice ID attendance, records
- **Advanced Tech Stack** overview
- **The Student's Journey** — 3 phases: enrollment, biometric registration, personal dashboard
- **Call-to-action banner and footer** with the Data Tales credit
- **Responsive** layout for desktop, tablet and mobile

## Run Locally

```bash
cd snapclass/landing-page

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open **http://localhost:5002**.

## Deploy to Vercel

`vercel.json` already routes all requests to `app.py` using `@vercel/python`.

1. Push the project to GitHub.
2. Import the repo (or the `landing-page` folder) at [vercel.com/new](https://vercel.com/new).
3. Deploy. No extra configuration is needed.

## Customizing

| What | Where |
|------|-------|
| Content and sections | `templates/index.html` |
| Colors, fonts, layout | `static/css/style.css` (theme colors in `:root`) |
| Screenshots | `static/img/demo/` |
| Links to the live app | "Start AI Attendance" buttons in `index.html` |

---

## 🔐 Privacy & Security

- Face and voice **embeddings** (numeric vectors) are stored, not raw images or audio.
- Teacher passwords are hashed with bcrypt.
- Enable Supabase **Row Level Security** and keep API keys private before deploying publicly.
- Get consent from students before collecting biometric data, and follow your institution's and region's data-protection rules.

## 🧩 Known Limitations & Roadmap

- Recognition accuracy depends on lighting, camera quality and image resolution.
- Voice attendance works best in quiet rooms with students speaking one at a time.
- **Planned:** liveness detection (anti-spoofing), CSV/Excel export of attendance, student analytics, admin dashboard, multi-teacher subjects.

## 🤝 Contributing

Contributions, issues and feature requests are welcome.

1. Fork the project
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

Distributed under the MIT License. See the `LICENSE` file for details.

## 🙌 Acknowledgements

- Built with ❤️ by **Data Tales**
- [dlib](http://dlib.net/) and [face_recognition_models](https://github.com/ageitgey/face_recognition_models)
- [Resemblyzer](https://github.com/resemble-ai/Resemblyzer)
- [Streamlit](https://streamlit.io/) · [Flask](https://flask.palletsprojects.com/) · [Supabase](https://supabase.com/) · [Vercel](https://vercel.com/)
