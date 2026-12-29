# SmartHire AI — Enhanced dashboard release

## Added
- Employer dashboard now has five clear KPI cards: vacancies, CV applications, applications awaiting review, direct offers sent, and public CV profiles.
- Consolidated employer inbox lists every candidate application across the company's vacancies, including contact details, skills-match score, CV download, status and direct-offer action.
- Vacancy cards remain available with links to each vacancy's full applicant list.
- Candidate search cards now include a direct hiring proposal action.
- Employers can send private proposals linked to an existing active vacancy or for a separate direct role, with package, work mode, location and message.
- Candidate dashboard now has a hiring-offers section. Candidates can accept or decline proposals.
- Employer offer tracker shows pending, accepted and declined responses.
- Accepting an offer linked to an applied vacancy also marks that application as hired.
- Added responsive styling while retaining the SmartHire forest-green and lime visual theme.
- Added `hiring_offers` table through a non-destructive SQLite startup migration.

## Existing functionality retained
- Candidate/company registration and login
- Vacancy publishing, search, filters, company directory
- CV upload, visibility control and protected download
- Job applications, skill matching and application status changes
- Employer candidate discovery and admin dashboard

## Verification
- Python syntax compilation passed for application and database modules.
- SQLite schema creation and `hiring_offers` table verification passed.
- Template `url_for` references were checked against registered Flask endpoint function names.
- Full Flask browser/integration test could not be run in the build environment because Flask packages were not available offline. Run the app locally using the included requirements file before demo/submission.
