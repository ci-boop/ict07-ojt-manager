# REST API & 3NF Database Specification

## 1. Third Normal Form (3NF) Schema Summary
* **`app_user` (`id` PK):** Stores unique `username`, unique `email`, salted `PBKDF2` `password`, and `role` (`STUDENT` | `MENTOR`).
* **`intern_profiles` (`id` PK, `user_id` FK/UK, `mentor_id` FK):** Stores `student_id_number` (UK), `company_name`, `department`, `required_hours`, and `start_date`.
* **`daily_logs` (`id` PK, `intern_id` FK):** Stores `log_date`, `time_in`, `time_out`, `rendered_hours`, `task_description`, `status` (`PENDING` | `APPROVED` | `REJECTED`), and `mentor_remarks`.
* **`weekly_reports` (`id` PK, `intern_id` FK):** Stores `week_number` (unique per intern), `pdf_file`, `uploaded_at`, `milestone_grade`, and `feedback`.
* **`security_audit_logs` (`id` PK, `user_id` FK):** Logs administrative state changes with `ip_address`, `action`, `endpoint`, and `created_at`.

## 2. RESTful JSON & File Export Endpoints

| Method | Endpoint | Allowed Role | Request Body / Query | Response |
| :--- | :--- | :--- | :--- | :--- |
| `POST` | `/api/student/clock/` | `STUDENT` | Empty POST + `X-CSRFToken` | `200`/`201` JSON (`action`, `message`, `log`) |
| `POST` | `/api/student/logs/` | `STUDENT` | JSON `{log_date, time_in, time_out, task_description}` | `201` JSON (`message`, `log`) |
| `DELETE` | `/api/student/logs/<id>/` | `STUDENT` | Empty DELETE + `X-CSRFToken` | `200` JSON (`message`) |
| `POST` | `/api/student/reports/upload/` | `STUDENT` | `multipart/form-data` (`week_number`, `pdf_file`) | `201` JSON (`message`, `report`) |
| `GET` | `/api/mentor/trainees/` | `MENTOR` | Query `?risk=all\|on_track\|behind\|completed` | `200` JSON (`trainees[]`) |
| `POST` | `/api/mentor/logs/<id>/review/` | `MENTOR` | JSON `{status: "APPROVED"\|"REJECTED", remarks}` | `200` JSON (`message`, `log_id`, `status`) |
| `POST` | `/api/mentor/reports/<id>/grade/` | `MENTOR` | JSON `{grade, feedback}` | `200` JSON (`message`, `report_id`, `milestone_grade`) |
| `GET` | `/api/analytics/hours/` | Both | None | `200` JSON (`labels[]`, `approved[]`, `remaining[]`) |
| `GET` | `/api/reports/export/csv/` | Both | Optional `?intern_id=<id>` (Mentor) | `200` `text/csv` attachment |
| `GET` | `/api/reports/export/pdf/` | Both | Optional `?intern_id=<id>` (Mentor) | `200` `application/pdf` attachment |
