# SmartHire AI V3 — Platform administration and vacancy control

## Added
- Employer vacancy lifecycle: open, on hold, closed, reopen and permanent removal.
- Administrator control centre with account and recruitment statistics.
- Detailed candidate/company account directory, including email, phone, location, company details, registration date and activity counts.
- Optional profile photo upload during registration; photos are stored privately and shown to administrators.
- Account review flags with reason, suspension/reactivation and permanent removal.
- Admin vacancy moderation: hold, reopen, close and remove.
- `create_admin.py` utility to create the first admin account securely from the terminal.

## Safety notes
- A review flag is not a fraud verdict.
- Account suspension blocks login.
- Removing an account cascades related platform records through SQLite foreign keys.
- Back up the database and uploads before upgrading.
