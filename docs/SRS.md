# Software Requirements Specification (SRS)
## ICT 07: Automated Internship & Capstone Tracking System (OJT Manager)

### 1. Purpose & System Overview
The **OJT Manager** is a full-stack web application designed for 4th-year BSCS students, faculty advisors, and industry mentors to track rendered On-the-Job Training (OJT) hours, daily task logs, weekly PDF milestone reports, and completion risk analytics.

### 2. User Roles & Functional Requirements
* **Role 1 — Student Trainee (`STUDENT`):**
  * **Real-Time Attendance (`POST /api/student/clock/`):** Toggle daily clock-in and clock-out timestamps asynchronously with automatic elapsed-hour calculation.
  * **Daily Task Log Management (`POST /api/student/logs/`, `DELETE /api/student/logs/<id>/`):** Submit completed daily shifts via modal forms with dual-layer validation and delete unreviewed `PENDING` logs inline.
  * **Weekly PDF Deliverable Uploads (`POST /api/student/reports/upload/`):** Upload weekly progress reports restricted to `.pdf` files (`application/pdf` MIME type, `%PDF-` magic-byte header check, and `<= 5 MB` file size).
  * **Progress & DTR Exports:** Monitor live approved-hour progress bars and download verified Daily Time Records (DTR) in CSV or PDF format.

* **Role 2 — Faculty Advisor / Industry Mentor (`MENTOR`):**
  * **AJAX Risk-Status Filtering (`GET /api/mentor/trainees/?risk=`):** Filter assigned trainees dynamically across `All`, `On Track (>= 50%)`, `Behind (< 50%)`, and `Completed (100%)`.
  * **Inline Log Verification (`POST /api/mentor/logs/<id>/review/`):** Approve or reject pending daily logs with remarks without full page reloads.
  * **Milestone Grading (`POST /api/mentor/reports/<id>/grade/`):** Evaluate weekly PDF reports (`0–100`) and record feedback.
  * **Analytics & Security Auditing:** View Chart.js rendered-vs-remaining hour breakdowns and inspect `SecurityAuditLog` records.

### 3. Non-Functional & Security Controls
* **Database Integrity:** MySQL schema normalized to Third Normal Form (3NF) with explicit primary keys, foreign key constraints, and indexes.
* **Access Control:** Custom `RBACMiddleware` redirects unauthenticated requests (`302`/`401`) and returns HTTP `403 Forbidden` for cross-role access attempts.
* **Vulnerability Hardening:** Salted `PBKDF2` password hashing, Django ORM parameterized queries, CSRF token headers (`X-CSRFToken`) on all mutating `fetch()` requests, DOM text escaping (`textContent`) against XSS, and `.env` credential isolation.
