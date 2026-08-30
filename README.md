# 🚀 AI Career Copilot

**AI-powered resume analysis and career guidance platform** built with Flask, OpenAI, and a modern glassmorphism UI.

Upload your resume (PDF or plain text) and get instant AI-driven insights — skill scoring, strengths & weaknesses, career path recommendations, and actionable suggestions to land your dream job.

---

## ✨ Features

| Feature | Description |
|---|---|
| **AI Resume Analysis** | GPT-4o-mini powered deep analysis with structured JSON output |
| **Skill Detection & Scoring** | Identifies skills and rates proficiency (Beginner → Expert, 0–100) |
| **Strengths & Weaknesses** | Highlights what stands out and what needs improvement |
| **Career Path Matching** | AI-curated career suggestions with match percentages |
| **Actionable Suggestions** | Specific, practical tips to improve your resume |
| **PDF & Text Upload** | Drag-and-drop PDF upload or paste raw text |
| **Report History** | All past analyses saved and accessible from the dashboard |
| **User Authentication** | Secure signup/login with hashed passwords (Werkzeug) |
| **Dual Database Support** | TiDB Cloud (MySQL) in production, SQLite for local dev |
| **Modern UI** | Dark glassmorphism design with animations and responsive layout |

---

## 📁 Project Structure

```
AI_Career_Copilot/
│
├── app.py                  # Flask app factory, blueprint registration, error handlers
├── auth.py                 # Authentication blueprint (signup, login, logout, login_required)
├── routes.py               # Main blueprint (dashboard, analyze, report CRUD)
├── ai.py                   # OpenAI integration — resume → structured JSON analysis
├── db.py                   # Database engine setup (TiDB Cloud / SQLite fallback)
├── models.py               # SQLAlchemy models (User, Report)
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (API keys, DB credentials)
├── .gitignore              # Git ignore rules
├── .htmlvalidate.json      # HTML linter config for Jinja2 template compatibility
│
├── static/
│   ├── css/
│   │   └── style.css       # Complete design system — glassmorphism, animations, responsive
│   └── js/
│       └── app.js          # Client-side JS — tabs, drag-drop upload, skill bars, loading
│
├── templates/
│   ├── base.html           # Base layout — navbar, flash messages, loading overlay
│   ├── landing.html        # Public landing page with hero, features, trust bar, CTA
│   ├── login.html          # Login form
│   ├── signup.html         # Signup form with password confirmation
│   ├── dashboard.html      # User dashboard — resume upload (paste/file) + report history
│   ├── report.html         # Detailed analysis report view
│   ├── 404.html            # Not Found error page
│   └── 500.html            # Internal Server Error page
│
└── tests/
    └── test_signup.py      # Unit tests — auth flow, page rendering, form validation
```

---

## 🔄 Application Workflow

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│   Landing    │────▶│   Sign Up    │────▶│  Dashboard   │
│   Page (/)   │     │  /signup     │     │  /dashboard  │
└──────────────┘     └──────────────┘     └──────┬───────┘
       │                                         │
       │              ┌──────────────┐           │  Upload resume
       └─────────────▶│   Log In     │───────────┘  (paste text or
                      │   /login     │              drag-drop PDF)
                      └──────────────┘                    │
                                                          ▼
                      ┌──────────────┐     ┌──────────────────────┐
                      │   Report     │◀────│   AI Analysis        │
                      │  /report/:id │     │   (OpenAI GPT-4o)    │
                      └──────────────┘     └──────────────────────┘
```

### Step-by-Step Flow

1. **Landing Page** → User visits `/` and sees the marketing page
2. **Authentication** → User signs up or logs in (passwords hashed with Werkzeug)
3. **Dashboard** → Authenticated users see the upload form + past report history
4. **Resume Upload** → User pastes text or drags a PDF/TXT file
5. **AI Analysis** → Resume text is sent to OpenAI GPT-4o-mini with a structured prompt
6. **Report Saved** → JSON result is stored in the database linked to the user
7. **Report View** → User sees scored skills, strengths, weaknesses, suggestions, and career paths
8. **Report Management** → Users can revisit or delete past reports

---

## 🏗️ Architecture

### Backend (Python / Flask)

| Module | Responsibility |
|---|---|
| `app.py` | Creates the Flask app, registers blueprints, initializes DB, defines error handlers |
| `auth.py` | `auth_bp` blueprint — signup, login, logout routes + `@login_required` decorator |
| `routes.py` | `main_bp` blueprint — home, dashboard, analyze (POST), view/delete report |
| `ai.py` | Wraps OpenAI API call with a career-coach system prompt; returns structured JSON |
| `db.py` | Configures SQLAlchemy engine (TiDB Cloud with SSL or SQLite fallback) |
| `models.py` | `User` model (fullname, username, email, password_hash) and `Report` model (resume_text, result JSON) |

### Frontend (Jinja2 + CSS + JS)

| Layer | Details |
|---|---|
| **Templates** | Jinja2 templates extending `base.html` with block inheritance |
| **CSS** | Single `style.css` with CSS custom properties, glassmorphism cards, gradient accents, responsive breakpoints |
| **JavaScript** | `app.js` handles tab switching, drag-and-drop file upload, skill bar animations, form loading overlays |

### Database Schema

```
users                          reports
┌────────────────────┐         ┌────────────────────────┐
│ id (PK)            │    1:N  │ id (PK)                │
│ fullname           │────────▶│ user_id (FK → users)   │
│ username (unique)  │         │ resume_text            │
│ email (unique)     │         │ result (JSON string)   │
│ password_hash      │         │ created_at             │
│ created_at         │         └────────────────────────┘
└────────────────────┘
```

---

## ⚙️ Setup & Installation

### Prerequisites

- Python 3.9+
- An [OpenAI API key](https://platform.openai.com/api-keys)

### 1. Create a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
# Required
OPENAI_API_KEY=sk-your-openai-key-here
SECRET_KEY=your-secret-key-here

# Optional — TiDB Cloud (leave empty to use SQLite)
DB_HOST=
DB_PORT=4000
DB_USERNAME=
DB_PASSWORD=
DB_DATABASE=test
```

### 4. Run the application

```bash
python app.py
```

The app will start at **http://127.0.0.1:5000**

---

## 🧪 Running Tests

```bash
python -m pytest tests/ -v
```

Or with unittest directly:

```bash
python -m unittest tests.test_signup -v
```

**Test coverage includes:**
- Landing, login, and signup page rendering
- Successful signup flow
- Password mismatch validation
- Dashboard requires authentication
- Logout clears session

---

## 🛡️ Security

- Passwords hashed using **Werkzeug** (`generate_password_hash` / `check_password_hash`)
- Session-based authentication with Flask's signed cookies
- All database queries scoped to the authenticated user's ID
- File uploads restricted to PDF and TXT formats
- Resume text validated for minimum length before API calls

---

## 🧰 Tech Stack

| Layer | Technology |
|---|---|
| **Backend** | Python 3, Flask, SQLAlchemy |
| **AI Engine** | OpenAI GPT-4o-mini |
| **Database** | TiDB Cloud (MySQL) / SQLite |
| **Auth** | Werkzeug password hashing, Flask sessions |
| **Frontend** | Jinja2, Vanilla CSS (glassmorphism), Vanilla JS |
| **PDF Parsing** | PyPDF2 |

---

## 📄 License

This project is for educational and personal use.

---

<p align="center">
  Built with ❤️ using Flask & OpenAI
</p>
