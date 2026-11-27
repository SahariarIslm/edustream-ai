# EduStream AI — Progress Tracker

Last updated: 2026-11-27

## Current position
- Milestone: 1 — Python + OOP
- Week: 1
- Mode: **7-day sprint (Nov 27 – Dec 3)**, new office-e joining Dec 4
- Time budget: ~12 hrs/day, 7 hrs ghum (non-negotiable)
- Sprint goal: shob 6 milestone-er **thin slice** (working demo). Senior-level depth + DSA mastery sprint-er pore, weekday-te.

## 7-day sprint plan
| Day | Date | Focus | Done when |
|-----|------|-------|-----------|
| 1 | Nov 27 | M1: Python OOP package (Course, Lesson, Student, Enrollment), dataclasses, type hints, pytest | Django chhara package + 8–10 tests pass |
| 2 | Nov 28 | M2: Django models, migrations, auth, Course/Lesson/Enrollment DRF APIs | CRUD + enroll API kaj kore |
| 3 | Nov 29 | M2: roles/permissions, pagination, progress tracking, N+1 fix, API tests | Instructor/student roles + tests |
| 4 | Nov 30 | M3: FastAPI service, Pydantic, Docker Compose, Redis + Celery | Django ↔ FastAPI HTTP call, compose up |
| 5 | Dec 1 | M4: upload → Celery → FFmpeg → HLS (2 resolutions) → browser player | Video 360p/720p HLS-e play hoy |
| 6 | Dec 2 | M5: transcript (Whisper), chunking, embeddings (pgvector), "Ask this video" | Timestamp shoho answer |
| 7 | Dec 3 | M6: half day — EC2 + S3 (+RDS jodi shomoy thake) deploy, README + architecture diagram. Bikel theke **rest** | Public URL + README |

Protidin: ~1 hr DSA (shudhu project-e use hoy emon topic) + 30 min self-quiz (Explain/Defend).

## Sprint-e ja cut kora holo (pore korbe)
- DSA full 8-step mastery (70 problems, spaced revision)
- CloudFront, ECS, CI/CD, CloudWatch alerts, load test
- Deep "Break" phase (failure scenario testing)

## Milestone status
| # | Milestone | Weeks | Status |
|---|-----------|-------|--------|
| 1 | Python + OOP | 1–2 | In progress |
| 2 | Django + DRF | 3–4 | Not started |
| 3 | FastAPI + networking + microservices | 5–6 | Not started |
| 4 | Video compression + streaming | 7–8 | Not started |
| 5 | LLM + RAG | 9–10 | Not started |
| 6 | AWS + production | 11–12 | Not started |

## Done
- 2026-10-02: Repo structure + git setup (`github.com/SahariarIslm/edustream-ai`), Week 1 plan (`docs/weekly/WEEK1_PLAN.md`, ekhon sprint-er karone outdated)
- 2026-11-27: `dsa/` record setup — `DSA_LOG.md` (source), `build_pdf.py`, `EduStream_DSA_Record.pdf` (18 ta planned use)

## In progress
- Day 1: venv + `pyproject.toml` + pytest, `Course` ar `Lesson` dataclass (Task 1, `WEEK1_PLAN.md`-e hint)

## Next task
- `Student`, `Enrollment`, `EnrollmentService` (duplicate check) → DSA log-er prothom entry

## Weak areas (interview / concept)
- (quiz-er por ekhane likhbe)

## DSA tracker
Detail record: `dsa/EduStream_DSA_Record.pdf` (kothay, kon method/route-e, keno).
Mastery checklist: explain · scratch implementation · tests · Big-O · alternative comparison · EduStream use · 3–5 problems · revise (1 week, 1 month)
Sprint priority: Big-O, hash maps, stacks/queues, heaps (top-k), LRU.

| Topic | Explain | Implement | Tests | Big-O | Compare | EduStream use | Problems solved | Revise 1w | Revise 1m |
|-------|---------|-----------|-------|-------|---------|---------------|-----------------|-----------|-----------|
| Big-O | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Arrays / lists / strings | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Hash maps / sets | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Stacks / queues | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Searching / sorting | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Linked lists | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Recursion | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Two pointers / sliding window / prefix sums | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Trees / BST | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Heaps / priority queues | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Graphs / BFS / DFS / topological sort | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Greedy / intervals | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| LRU / caching | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Tries / top-k / nearest neighbour | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |

## Revision due
- (topic, date)

## Decisions (ADR index)
- 2026-11-27: Dec 4 deadline-er jonno 12-week roadmap theke 7-day thin-slice sprint-e switch. Depth pore.
- 2026-11-27: `dsa/` = documentation (kothay/keno), `dsa-notebook/` = scratch implementation + problem practice.

## Session log
- 2026-10-02: Project setup, roadmap review, repo structure.
- 2026-11-27: Deadline (Dec 4 joining) fix holo, 7-day sprint plan. Repo check: shudhu structure, code nai. `dsa/` record banano holo, PROGRESS.md repo-te sync.
