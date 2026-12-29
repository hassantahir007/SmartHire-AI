# Test Plan, Test Cases and Requirements Traceability Matrix
## SmartHire AI — Version 1.0

## 1. Test strategy
- Unit tests: skill matching function and validation/business logic.
- Integration tests: Flask routes with temporary/test database.
- System tests: end-to-end registration, login, job posting, applying and reviewing.
- Black-box testing: validate visible input/output behavior.
- White-box testing: verify role-check and matching branches.
- Record actual execution date, tester, result and defect ID before submission.

## 2. Test cases
| Test ID | Requirement | Test data/action | Expected result | Type | Actual result |
|---|---|---|---|---|---|
| TC-01 | FR-01/02 | Register with valid details | Account created | Black-box | Pending |
| TC-02 | FR-02 | Register duplicate email | Friendly error; no duplicate row | Black-box | Pending |
| TC-03 | FR-02 | Password shorter than 8 chars | Validation error | Black-box | Pending |
| TC-04 | FR-03 | Correct email/password | User reaches correct dashboard | Black-box | Pending |
| TC-05 | FR-03 | Incorrect password | Login rejected | Black-box | Pending |
| TC-06 | FR-04 | Job seeker opens employer route | HTTP 403 | White-box | Pending |
| TC-07 | FR-06 | Employer submits valid job | Job is saved and visible | Integration | Pending |
| TC-08 | FR-07 | Employer changes own job to Closed | Job no longer appears in open listings | Integration | Pending |
| TC-09 | FR-08 | Search by a skill keyword | Matching open jobs displayed | Black-box | Pending |
| TC-10 | FR-09 | Apply without resume profile | Application blocked with message | Black-box | Pending |
| TC-11 | FR-10 | Apply twice to same job | Second application rejected | Integration | Pending |
| TC-12 | FR-11 | Candidate has 2 of 4 required skill terms | Score is 50% | Unit | Pending |
| TC-13 | FR-13/14 | Employer reviews own candidate | Status is updated | Integration | Pending |
| TC-14 | NFR-07 | Open page at mobile viewport | Content reflows without horizontal overflow | System | Pending |

## 3. Unit test example
Run `py -m unittest discover -s tests -v`. Test file `tests/test_matching.py` validates exact score behavior.

## 4. Requirements Traceability Matrix
| Requirement | Design component | Test cases |
|---|---|---|
| FR-01, FR-02 | Registration route, users table | TC-01, TC-02, TC-03 |
| FR-03, FR-04 | Login route, decorators | TC-04, TC-05, TC-06 |
| FR-05 | Resume route, resumes table | TC-10 |
| FR-06, FR-07 | Job routes, jobs table | TC-07, TC-08 |
| FR-08 | Jobs search route | TC-09 |
| FR-09, FR-10 | Apply route, applications table | TC-10, TC-11 |
| FR-11 | `calculate_skill_match` | TC-12 |
| FR-12, FR-13, FR-14 | Dashboards and review route | TC-13 |
| NFR-07 | Responsive CSS | TC-14 |

## 5. Defect / bug log
| Bug ID | Description | Severity | Status | Fix / retest evidence |
|---|---|---|---|---|
| BUG-01 | [Record discovered defect] | [Low/Medium/High] | [Open/Closed] | [Evidence] |

## 6. QA review record
| Review date | Artifact reviewed | Reviewer | Findings | Resolution |
|---|---|---|---|---|
| [Date] | SRS / code / diagrams | [Name] | [Actual findings] | [Action] |


## Two-way recruitment and direct hiring offers
Employers can review candidate CV applications in their company dashboard and can also send a private hiring proposal to a candidate whose CV is public or who has applied to one of that employer’s vacancies. A proposal records role, compensation, work mode, location and message. Candidates can accept or decline proposals. Employers can track pending, accepted and declined offers. Applications and direct offers are separate records.
