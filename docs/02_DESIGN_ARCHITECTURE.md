# Design and Architecture Document
## SmartHire AI — Version 1.0

## 1. Architecture
SmartHire AI uses a simple layered MVC-style architecture:
1. Presentation layer: HTML/Jinja templates, CSS and JavaScript.
2. Application/controller layer: Flask routes in `app.py`, session and role checks, form validation.
3. Business logic/data-access layer: matching function and SQLite connection functions in `database.py`.
4. Data layer: SQLite tables in `instance/smarthire.db`.

### Request flow
Browser → Flask route/controller → validation/business logic → database access → SQLite → rendered template → Browser.

## 2. Design patterns
1. **MVC (Model–View–Controller):** routes coordinate requests, database functions manage data access, and Jinja templates render views. It separates UI from request handling and data.
2. **Decorator pattern:** `signed_in` and `role_required` wrap route functions with authentication/authorization checks without duplicating checks in every route.
3. **Data Access Object (DAO) style:** `get_db_connection()` centralizes database connection creation and keeps SQL access consistent.

## 3. Key design decisions
- SQLite is selected because it is file-based and included with Python; no separate database server is required.
- Password hashing uses Werkzeug security helpers.
- Parameterized SQL statements reduce SQL injection risk.
- The matching baseline tokenizes required and candidate skills and computes overlap percentage. This is explainable and testable for the MVP.
- Employer actions are constrained to vacancies owned by the signed-in employer.

## 4. Module responsibilities
See `00_PROJECT_OVERVIEW.md` for seven feature modules and their four MVP workstreams.


## Two-way recruitment and direct hiring offers
Employers can review candidate CV applications in their company dashboard and can also send a private hiring proposal to a candidate whose CV is public or who has applied to one of that employer’s vacancies. A proposal records role, compensation, work mode, location and message. Candidates can accept or decline proposals. Employers can track pending, accepted and declined offers. Applications and direct offers are separate records.
