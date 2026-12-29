# Project Management Plan
## SmartHire AI — Agile/Scrum

### Team roles (assign actual members)
| Role | Responsibility | Assigned member |
|---|---|---|
| Product Owner / stakeholder liaison | Prioritize backlog and confirm requirements | [Member 1] |
| Scrum Master / project coordinator | Sprint planning, review, issue tracking | [Member 2] |
| Backend developer | Flask routes, authentication, database | [Member 3] |
| Frontend developer | UI, templates, responsive styling | [Member 4] |
| QA / test lead | Test cases, execution, bug log, RTM | [Member 5] |
| Documentation / integration lead | UML, SRS, Git integration, final report | [Member 6] |

### Product backlog
| Priority | Backlog item | Acceptance reference |
|---|---|---|
| Must | Registration/login and role authorization | FR-01 to FR-04 |
| Must | Job seeker resume profile | FR-05 |
| Must | Employer job posting/status management | FR-06, FR-07 |
| Must | Browse/search jobs and apply | FR-08 to FR-10 |
| Must | Application tracking and review | FR-12 to FR-14 |
| Should | Skills matching score | FR-11 |
| Should | Responsive visual interface | NFR-01, NFR-07 |

### Suggested sprint plan
| Sprint | Duration | Planned outcome |
|---|---|---|
| Sprint 1 | 2 days | Requirements, SRS, wireframes, repository setup |
| Sprint 2 | 3 days | Database, registration, login, role access |
| Sprint 3 | 3 days | Resume profile, job posting, job discovery |
| Sprint 4 | 3 days | Applications, status review, skill matching |
| Sprint 5 | 2 days | Testing, bug fixing, documentation and demo |

### WBS
1. Initiation: problem definition, stakeholder identification, scope.
2. Requirements: elicitation, SRS, user stories, acceptance criteria.
3. Design: use case, activity, class, sequence, ERD, wireframes, architecture.
4. Implementation: database, authentication, profiles, jobs, applications, matching.
5. Verification: unit, integration, system tests, bug fixing, RTM.
6. Delivery: deployment guide, user manual, final report, exhibition presentation.

### Effort estimate (story points)
| Workstream | Estimate |
|---|---:|
| Identity and role access | 5 |
| Profile and job management | 8 |
| Application workflow | 5 |
| Skill matching | 3 |
| Testing, integration and documentation | 8 |
| Total | 29 |

### Risk register
| Risk | Probability | Impact | Mitigation |
|---|---|---|---|
| Scope expansion beyond MVP | Medium | High | Product Owner approves backlog changes; defer extras |
| Integration conflicts | Medium | Medium | Shared naming conventions, small commits, integration checks |
| Database/schema errors | Medium | High | ERD review, constraints, backup demo database |
| Late testing | Medium | High | QA starts test cases during implementation |
| Team member availability | Medium | Medium | Assign backup owner and keep task board updated |
| Weak matching accuracy | Medium | Medium | Explain score limitations; test known examples |

### Git workflow
Use GitHub with `main` as stable branch and short feature branches such as `feature/auth`, `feature/jobs`, `feature/matching`. Make meaningful commits, open issues for bugs, review changes before merge, and tag a tested release (e.g. `v1.0-demo`). Each of the six members should make genuine commits reflecting their own work.

### Sprint review and retrospective record
Complete this table after each sprint; do not fabricate outcomes.
| Sprint | Demo/review notes | What went well | Improvement action | Date |
|---|---|---|---|---|
| 1 | [To be completed] | [To be completed] | [To be completed] | [Date] |
