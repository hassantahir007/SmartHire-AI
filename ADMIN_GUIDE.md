# SmartHire AI — Administrator Guide

## Create the first administrator
1. Open a terminal in the project root.
2. Run `py create_admin.py`.
3. Enter the administrator's name, email and a password of at least 12 characters.
4. Start the app with `py app.py` and sign in through the normal login page.
5. Open **Admin Control** from the navigation.

## Account moderation
- Review the registered account's name, email, role, phone, location, company/profile details, profile image and activity.
- Add a review flag with a reason when an account needs investigation.
- A flag is not proof of fraud. Investigate before taking action.
- Suspend accounts to block login; reactivate them when resolved.
- Permanently remove accounts only after checking the evidence and confirming the action.

## Vacancy moderation
- Hold: temporarily remove a vacancy from public job search.
- Reopen: make a held/closed vacancy visible again.
- Close: mark the recruitment as finished.
- Remove: permanently delete the vacancy and its associated applications.

## Data protection
- Back up `instance/smarthire.db`, `uploads/resumes/` and `uploads/profiles/` before upgrades.
- Admin profile images and CVs are served through role-protected routes, not public static URLs.
- This is an academic MVP. Public production deployment needs additional CSRF protection, audit logs, email verification, file malware scanning, rate limiting and a privacy/retention policy.
