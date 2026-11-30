# ICT 07: Automated Internship & Capstone Tracking System (OJT Manager)

Enterprise full-stack web application built with **Django 5.1**, **MySQL (3NF)**, **Bootstrap 5**, **Vanilla ES6+ Fetch API**, and **Chart.js** for managing student OJT hours, daily task logs, weekly PDF milestone reports, and mentor evaluations.

## Key Features & Honors Modules
* **Custom RBAC Middleware:** Enforces strict `STUDENT` vs. `MENTOR` route isolation (`302`/`401` unauthenticated; `403 Forbidden` unauthorized role).
* **Asynchronous Fetch API Workflows:** Live clock-in/clock-out toggle, modal task log submission, inline log deletion, AJAX trainee risk filtering, and inline mentor log verification without page reloads.
* **Hardened PDF Upload Pipeline:** Validates `.pdf` extension, `application/pdf` MIME type, 5 MB file size limit, and `%PDF-` binary signature.
* **Dynamic Analytics (Chart.js):** Stacked bar chart comparing approved vs. remaining OJT hours.
* **Honors Module 1 (+5 Pts) — Automated PDF/CSV Reporting Engine:** Server-side generation of verified Daily Time Record (DTR) exports in `.csv` and `.pdf` (ReportLab) formats.
* **Honors Module 2 (+5 Pts) — API Rate Limiting & Security Audit Middleware:** Per-IP request throttling (`429 Too Many Requests` above 60 req/min) and automated audit logging of state-changing mentor/report actions.

## First-Time Local Setup Instructions
1. **Clone the Repository:**
   ```bash
   git clone https://github.com/ci-boop/ict07-ojt-manager.git
   cd ict07-ojt-manager
   ```
2. **Create & Activate Virtual Environment:**
   ```bash
   python -m venv venv
   source venv/Scripts/activate
   pip install -r requirements.txt
   ```
3. **Configure Environment Variables:**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and set `SECRET_KEY`, `DB_NAME=ojt_manager_db`, `DB_USER=root`, and `DB_PASSWORD=`.
4. **Initialize MySQL Database:**
   * Start **MySQL** in XAMPP and create `ojt_manager_db` (`utf8mb4_unicode_ci`) in phpMyAdmin.
   * Import `database_seed.sql` via phpMyAdmin **or** run:
     ```bash
     python backend/manage.py migrate
     python backend/manage.py seed_data
     ```
5. **Run Development Server:**
   ```bash
   python backend/manage.py runserver
   ```
   Open `[http://127.0.0.1:8000/](http://127.0.0.1:8000/)` in your browser.

## Syncing Latest Updates (For Groupmates)
If you already cloned the repository earlier, pull the latest commits and refresh your local database before running the server:
```bash
git pull origin main
source venv/Scripts/activate
pip install -r requirements.txt
python backend/manage.py migrate
python backend/manage.py flush --no-input && python backend/manage.py seed_data
```
*(Alternatively, re-import the updated `database_seed.sql` into `ojt_manager_db` via phpMyAdmin.)*

## Demo Login Credentials
| Role | Username | Password |
| :--- | :--- | :--- |
| **Faculty / Industry Mentor** | `mentor1` | `Mentor1234!` |
| **Student Trainee (On Track)** | `student1` | `Student1234!` |
| **Student Trainee (Behind)** | `student2` | `Student1234!` |
| **Student Trainee (Completed)** | `student3` | `Student1234!` |