# SmartHire AI — Project Overview
**Project title:** SmartHire AI: AI-Assisted Job Portal and Recruitment Management System  
**Department:** Department of Computer Science, University of South Asia, Lahore  
**Team:** 6 members (enter names and roll numbers on the submission cover page)  
**Process model:** Agile / Scrum  
**Architecture:** Layered MVC-style Flask web application  
**Technology:** Python, Flask, SQLite, HTML, CSS, JavaScript

## Problem statement
Traditional recruitment often relies on manually comparing resumes with job requirements. This can make candidate discovery and application tracking time-consuming. SmartHire AI provides a centralized portal where employers publish vacancies and candidates maintain a skills profile, discover roles, apply, and receive an explainable skills-overlap score.

## Objectives
1. Provide secure registration and sign-in for job seekers and employers.
2. Allow employers to publish, view, and close vacancies.
3. Allow job seekers to maintain resume/profile information and search open jobs.
4. Support applications and employer review/status updates.
5. Calculate a transparent resume-to-job skills match score.
6. Maintain organized records in a relational SQLite database.
7. Deliver a usable, responsive interface and documented test/deployment process.

## Seven feature modules and MVP grouping
| Feature module | Main capability | MVP workstream |
|---|---|---|
| 1. Authentication & role access | Register, sign in/out, role checks | Identity |
| 2. Job seeker profile & resume | Skills, education, experience | Profile & jobs |
| 3. Employer workspace | Employer dashboard | Profile & jobs |
| 4. Job posting & management | Create and close vacancies | Profile & jobs |
| 5. Job discovery & search | Browse/search open roles | Profile & jobs |
| 6. Application management | Apply, track, shortlist/reject | Applications |
| 7. Resume matching | Skills-overlap percentage | Matching |

**Scope alignment:** The university guideline explicitly limits the implementation MVP to 3–4 core modules. The seven feature modules are therefore grouped into four core workstreams: (1) Identity and role access, (2) Profile/job management and discovery, (3) Applications, and (4) Explainable skills matching. The seven modules are not seven independent large systems.

## Stakeholders
- Job seekers: create profile, search roles, apply, track status.
- Employers/recruiters: publish vacancies and review applicants.
- Project team: requirements, design, implementation, testing and documentation.
- Instructor/evaluators: assess requirements, engineering process, quality and demonstration.

## Scope exclusions
Payment processing, video interviews, messaging/chat, external job-board integration, CV parsing from arbitrary PDF layouts, live third-party AI APIs, recommendation-model training, and production-scale HR integrations are outside the MVP.


## Two-way recruitment and direct hiring offers
Employers can review candidate CV applications in their company dashboard and can also send a private hiring proposal to a candidate whose CV is public or who has applied to one of that employer’s vacancies. A proposal records role, compensation, work mode, location and message. Candidates can accept or decline proposals. Employers can track pending, accepted and declined offers. Applications and direct offers are separate records.
