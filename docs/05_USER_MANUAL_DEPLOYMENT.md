# User Manual and Deployment Guide

## Installation (Windows)
1. Install Python 3 and VS Code.
2. Extract the SmartHire AI project ZIP.
3. Open the extracted `SmartHire_AI` folder in VS Code.
4. Open Terminal and run `py -m pip install -r requirements.txt`.
5. Run `py app.py`.
6. Open `http://127.0.0.1:5000` in a browser.

## Job seeker workflow
1. Select Get started and register as Job Seeker.
2. Sign in with the registered email and password.
3. Enter skills, education and experience in the Resume & Skills panel and save.
4. Browse open jobs or use search.
5. Apply to a vacancy. A skills-match percentage is shown.
6. View application status in the dashboard.

## Employer workflow
1. Register as Employer and sign in.
2. Enter job title, description, required skills, location and employment type.
3. Publish the vacancy.
4. Review candidate applications and their skill-match scores.
5. Update application status to Pending, Shortlisted or Rejected.
6. Change vacancy status to Open or Closed.

## Maintenance
- Back up `instance/smarthire.db` before schema changes.
- Keep dependencies updated and test after upgrades.
- Review access controls and database constraints after feature changes.
- Keep production secrets outside source code; enable HTTPS and CSRF protection before public deployment.
- Use anonymized/demo candidate data in presentations.

## Known limitations
The matching algorithm uses normalized keyword overlap. It does not understand context, synonyms, seniority, or resume PDF layout. A high score is not a hiring decision and must not be used as the sole selection criterion.
