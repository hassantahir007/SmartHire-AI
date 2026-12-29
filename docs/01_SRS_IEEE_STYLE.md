# Software Requirements Specification (SRS)
## SmartHire AI — Version 1.0
**Prepared for:** University of South Asia, Department of Computer Science  
**Prepared by:** [Team name and six member details to be completed]  
**Date:** 29 December 2026

### Version history
| Version | Date | Description | Author |
|---|---|---|---|
| 1.0 | 29-12-2026 | Initial SRS baseline | Project team |

## 1. Introduction
### 1.1 Purpose
This document specifies functional and non-functional requirements for SmartHire AI, a web-based job portal and recruitment management MVP.
### 1.2 Product scope
The system supports job seeker and employer accounts, profile/resume details, vacancy publishing and discovery, job applications, application status review, and explainable skills matching.
### 1.3 Definitions
- Job seeker: user who maintains a candidate profile and applies for vacancies.
- Employer: user who publishes vacancies and reviews applications.
- Skill-match score: percentage of distinct required-skill terms also found in the candidate's saved skills/resume text.
- MVP: minimum viable product.

## 2. Overall description
### 2.1 Product perspective
A browser-based client-server application. The Flask application handles routing, validation and business logic. SQLite stores users, jobs, resumes and applications.
### 2.2 User classes
1. Job seeker — can maintain own resume, browse open jobs, apply and view own applications.
2. Employer — can create/manage own vacancies and review applications for those vacancies.
3. Evaluator/administrator — evaluates the project; no separate admin portal is included in the current MVP.
### 2.3 Operating environment
Windows 10/11 development environment, Python 3, Flask, SQLite, and a modern browser. The app runs locally at `http://127.0.0.1:5000`.
### 2.4 Constraints
- Only registered users can use protected functions.
- A user has one of two roles: job seeker or employer.
- One job seeker can apply once to a particular vacancy.
- Passwords are stored as hashes.
- The skills matching method is a transparent keyword-overlap baseline, not a trained AI model.
- The implementation remains within four MVP workstreams.

## 3. Functional requirements
| ID | Requirement |
|---|---|
| FR-01 | The system shall allow a visitor to register as a job seeker or employer. |
| FR-02 | The system shall validate required registration fields and reject duplicate email addresses. |
| FR-03 | The system shall authenticate users using email and password. |
| FR-04 | The system shall restrict protected routes according to the signed-in user's role. |
| FR-05 | A job seeker shall be able to create/update skills, education and experience details. |
| FR-06 | An employer shall be able to publish a vacancy with title, description, skills and location. |
| FR-07 | An employer shall be able to open or close vacancies owned by that employer. |
| FR-08 | A visitor shall be able to browse and search open vacancies. |
| FR-09 | A job seeker with a saved profile shall be able to apply to an open vacancy. |
| FR-10 | The system shall prevent duplicate applications to the same vacancy by the same job seeker. |
| FR-11 | The system shall calculate a skills-overlap score when an application is submitted. |
| FR-12 | A job seeker shall be able to view their submitted applications and statuses. |
| FR-13 | An employer shall be able to view applications for their own vacancies. |
| FR-14 | An employer shall be able to mark an application Pending, Shortlisted or Rejected. |

## 4. Non-functional requirements
- NFR-01 Usability: forms use clear labels, validation and consistent navigation.
- NFR-02 Security: passwords are hashed; database queries use parameters; role checks protect actions.
- NFR-03 Privacy: candidate information is shown only to the relevant candidate and employers who own the vacancy applied to; demo data should be used for exhibition.
- NFR-04 Reliability: invalid form data must not be stored; database constraints prevent duplicate accounts/applications.
- NFR-05 Performance: common local page requests should respond within 2 seconds with a small demo dataset.
- NFR-06 Maintainability: routes, database access, templates, CSS and JS are separated into modules.
- NFR-07 Compatibility: responsive layout supports current desktop and mobile browsers.
- NFR-08 Accessibility: semantic headings, form labels and keyboard-focusable controls are provided.

## 5. User stories and acceptance criteria
| Story | User story | Acceptance criteria |
|---|---|---|
| US-01 | As a visitor, I want to register with a role so I can use the portal. | Valid details create one account; duplicate email is rejected; password under 8 characters is rejected. |
| US-02 | As a user, I want to sign in and out securely. | Correct credentials open role dashboard; incorrect credentials show an error; logout clears session. |
| US-03 | As an employer, I want to publish a vacancy. | Required fields are validated; saved job appears in open jobs list. |
| US-04 | As a job seeker, I want to save my skills and education. | Saved information is available when returning to dashboard. |
| US-05 | As a job seeker, I want to search and apply for a role. | Open roles can be searched; application requires a saved profile; duplicate application is blocked. |
| US-06 | As an employer, I want to review applicants. | Employer sees applicants to own jobs and can update allowed statuses. |
| US-07 | As a candidate/employer, I want a skills match score. | Score is between 0 and 100 and is based on overlap of normalized skill terms. |

## 6. External interface requirements
- User interface: responsive HTML pages rendered with Jinja templates.
- Software interface: Flask routes and SQLite database.
- Communication: HTTP on localhost for demonstration; HTTPS required for real deployment.
- Data interface: relational tables `users`, `jobs`, `resumes`, `applications`.

## 7. Data requirements
The ER diagram in `diagrams/ERD.mmd` describes the data model. User email is unique; application `(job_id, jobseeker_id)` is unique; foreign keys maintain referential integrity.

## 8. Assumptions and dependencies
Users have a modern browser and network access to the local host. Employer and candidate demo accounts are created through registration. Actual stakeholder feedback must be collected and added by the team; do not claim interviews or survey results that were not conducted.

## 9. Traceability
The initial requirements-to-test mapping is provided in `04_TEST_PLAN_AND_RTM.md`. The team must execute the tests and replace Pending with actual results before final submission.


## Two-way recruitment and direct hiring offers
Employers can review candidate CV applications in their company dashboard and can also send a private hiring proposal to a candidate whose CV is public or who has applied to one of that employer’s vacancies. A proposal records role, compensation, work mode, location and message. Candidates can accept or decline proposals. Employers can track pending, accepted and declined offers. Applications and direct offers are separate records.
