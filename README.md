# SmartHire AI — Professional Recruitment Portal

A university MVP for two-sided recruitment: candidates create profiles and upload CVs; companies create employer accounts, publish vacancies and review/apply hiring workflows. Built with Python Flask, SQLite, HTML, CSS and JavaScript.

## Features
- Candidate and company registration with role-based login and dashboards.
- Candidate profile details, CV upload (PDF/DOC/DOCX, 8 MB maximum), skills and CV visibility control.
- Company profile: organisation name, recruiter contact, phone, location, industry, website and description.
- Vacancy publishing with job title, category, location, on-site/hybrid/remote mode, employment type, salary, required skills and urgent/standard hiring priority.
- Public job search and filters; company directory and company profiles.
- Candidate applications and application status workflow (pending, shortlisted, rejected, hired).
- Employer talent search across candidates who have made their CV public. Private CVs are only accessible to the employer after the candidate applies to one of that employer's vacancies.
- Explainable skills-overlap matching percentage on applications.
- Admin dashboard and basic role access control.

## Run on Windows
1. Extract the ZIP.
2. Open the `SmartHire_AI_Professional` folder in VS Code.
3. Open Terminal → New Terminal.
4. Run:
   ```powershell
   py -m pip install -r requirements.txt
   py app.py
   ```
5. Open `http://127.0.0.1:5000`.

SQLite database is created automatically at `instance/smarthire.db`. Uploaded CVs are stored in `uploads/resumes/` and are not placed in a public static folder.

## Administrator setup
- Admin accounts are intentionally not publicly registerable.
- Create the first administrator from the project terminal with `py create_admin.py`. Enter the administrator name, email and a password of at least 12 characters.
- Sign in through the normal login page; the Admin Control link will appear in the navigation.
- The administrator can review registered candidate/company details, profile photos, registration email, contact details, account activity, and published vacancies.
- Admin actions include flagging an account for review with a reason, removing a flag, suspending/reactivating accounts, and removing accounts or vacancies.
- A scam flag is an internal review warning only; it is not proof of fraud. Review evidence before taking action.
- Employers can place vacancies on hold, reopen them, close them or permanently remove them. Only open vacancies appear in public job search.
- Change `SECRET_KEY` to a private environment value before any deployment beyond local demonstration.
- This is an academic MVP, not a production hiring service. Before public deployment, add CSRF protection, email verification, stronger file-content scanning, audit logging, rate limiting, backups and a privacy/retention policy.
- Candidate CV discovery respects the candidate's public/private choice. Employers can download private CVs only after the candidate has applied to one of their vacancies.

## Two-way hiring offers (added in this version)
- Employer dashboard includes a consolidated incoming-application inbox with candidate name, email, phone, vacancy, skill-match score, CV download, status and a direct-offer action.
- Employers can send a private hiring proposal to a public CV profile or to a candidate who has already applied to one of their own vacancies. A proposal can be linked to one of the employer's active vacancies or describe a direct role.
- Offer details include role title, compensation/package, work mode, location and a message with next steps.
- Candidates see proposals in their dashboard and can accept or decline. Employers can track pending, accepted and declined responses in the Offers area.
- Applications and direct offers are stored separately so the two recruitment paths remain clear.
- Existing SQLite databases are upgraded automatically: the `hiring_offers` table is created on application startup without deleting existing users, vacancies, CVs or applications.

## Platform administration and vacancy lifecycle (added in V3)
- Optional profile photos can be uploaded at registration (PNG/JPG/JPEG/WEBP). They are stored outside the public static folder and displayed only in the admin control centre.
- Admin overview includes counts for candidates, companies, vacancies, applications, flagged accounts and suspended accounts.
- Admin account directory shows registered email, role, company/profile details, phone, location, registration date and activity counts.
- Admin can flag/unflag, suspend/reactivate, or permanently remove non-admin accounts.
- Admin can hold, reopen, close or remove any vacancy.
- Employers can hold, reopen, close or remove their own vacancies. Closed/on-hold vacancies are excluded from public search.
- Existing databases are upgraded by additive SQLite migrations. Back up `instance/smarthire.db` and `uploads/` before upgrading.
