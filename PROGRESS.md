# EduStream AI — Progress Tracker

Last updated: 2026-11-27

## Context (source of truth — ager 12-week plan-er upore eta prioritize hobe)
- **Phase 1 — Sprint:** Fri Nov 27 → Thu Dec 3 (7 din). Dec 4 new office-e joining.
- Sprint goal: shob 6 milestone-er **thin slice** — end-to-end working demo.
- Sprint-e **DSA practice nai**. Shudhu code-e newa data structure/algorithm decision `dsa/DSA_LOG.md`-e log hobe (kothay, kon method/route, keno).
- Sprint-e AWS = **minimum deploy** (EC2 + S3, RDS optional). Baki AWS/production Phase 2-te.
- **Phase 2 — Depth:** Dec 5 → Feb 21 (~11 weeks, job-er pasha-pashi ~10–12 hrs/week). DSA mastery + AWS production + Break/Defend depth.
- Time budget (sprint): ~12 hrs/day, 7 hrs ghum (non-negotiable). Dec 3 bikel theke rest.
- Pichhiye porle: M6 cut hobe, M4/M5 na.
- Wallpaper: `docs/edustream_sprint_wallpaper_4k.png`.
- Starting point: Python syntax jana (kichu problem solving korechi), kintu **Python OOP ar Python project setup (venv, pip, pyproject.toml, pytest, package structure) ekdom notun**. Strong: PHP/Laravel, JavaScript, Docker. Tai Day 1 shuru: setup walkthrough Composer/npm analogy diye (~45 min), tarpor PHP OOP analogy diye Python OOP crash course (~2 hr).

## Current position
- Phase 1 (Sprint), Day 1 — Milestone 1 (Python + OOP)

## Milestone status
| # | Milestone | Sprint day | Date | Sprint scope (thin slice) | Status |
|---|-----------|-----------|------|---------------------------|--------|
| 1 | Python + OOP | Day 1 | Fri Nov 27 | Course/Lesson/Student/Enrollment, exceptions, EnrollmentService, 10+ tests | In progress |
| 2 | Django + DRF | Day 2–3 | Nov 28–29 | Models, auth, roles, CRUD + enroll + progress API, pagination, N+1 fix, API tests | Not started |
| 3 | FastAPI + microservices | Day 4 | Mon Nov 30 | FastAPI service, Pydantic, Django ↔ FastAPI HTTP, Docker Compose, Redis + Celery, health checks | Not started |
| 4 | Video + streaming | Day 5 | Tue Dec 1 | Upload → Celery → FFmpeg → HLS 360p/720p → browser player | Not started |
| 5 | LLM + RAG | Day 6 | Wed Dec 2 | Whisper transcript, chunking, pgvector, "Ask this video" with timestamps | Not started |
| 6 | AWS + production | Day 7 (half) | Thu Dec 3 | EC2 + S3 (+RDS optional), env/secrets, README + architecture diagram | Not started |

Protidin: 30 min self-quiz (Explain/Defend).

## Phase 2 — Dec 4-er pore (DSA + AWS + depth)
Budget: weekday ~1–1.5 hr, weekend 4–5 hr (~10–12 hrs/week). Prothom shoptah halka — new job onboarding age.

| Block | Dates | DSA (8-step mastery) | AWS / production | Depth (Break → Defend) |
|-------|-------|----------------------|------------------|------------------------|
| P2.1 | Dec 5–13 | Big-O, arrays/strings, hash maps/sets | — (rest + onboarding) | M1 code Break: None, empty, huge input |
| P2.2 | Dec 14–27 | Stacks/queues, searching/sorting, linked lists, recursion | RDS PostgreSQL (jodi sprint-e skip), Secrets Manager, IAM least privilege | M2: transaction, select_for_update, N+1 measure |
| P2.3 | Dec 28–Jan 10 | Two pointers, sliding window, prefix sums, trees/BST | SQS (Redis broker replace), EC2 → ECS | M3: timeout, retry, idempotency failure tests |
| P2.4 | Jan 11–24 | Heaps, graphs/BFS/DFS/topo sort | CloudFront for HLS, signed URLs, S3 lifecycle | M4: CRF/bitrate vs size measurements, job failure recovery |
| P2.5 | Jan 25–Feb 7 | Greedy/intervals, LRU, tries, top-k, nearest neighbour | VPC public/private subnets, security groups, CloudWatch logs/metrics/alarms, backups | M5: RAG evaluation set, hallucination control, token cost |
| P2.6 | Feb 8–21 | Throughput, cache hit rate, memory/pagination cost measure | GitHub Actions CI/CD, load test, cost estimate, runbook | M6: ADRs, runbook, demo video |

Protita DSA topic: explain · scratch implementation · tests · Big-O · alternative comparison · EduStream use · 3–5 problems · revise (1 week, 1 month). Revision date "Revision due"-e likha hobe.

## Done
- 2026-10-02: Repo structure + git setup (`github.com/SahariarIslm/edustream-ai`), Week 1 plan (`docs/weekly/WEEK1_PLAN.md`, ekhon outdated)
- 2026-11-27: `dsa/` record setup — `DSA_LOG.md` (source), `build_pdf.py`, `EduStream_DSA_Record.pdf` (18 ta planned use)
- 2026-11-27: Sprint wallpaper (`docs/edustream_sprint_wallpaper_4k.png`)

## In progress
- Day 1: venv + `pyproject.toml` + pytest, `Course` ar `Lesson` dataclass

## Next task
- `add_lesson()` duplicate order check, tarpor `Student`, `Enrollment`, `EnrollmentService` → DSA log-er prothom entry

## Weak areas (interview / concept)
- (quiz-er por ekhane likhbe)

## DSA tracker (Phase 2-e shuru)
Detail record: `dsa/EduStream_DSA_Record.pdf` (kothay, kon method/route-e, keno).

| Topic | Block | Explain | Implement | Tests | Big-O | Compare | EduStream use | Problems solved | Revise 1w | Revise 1m |
|-------|-------|---------|-----------|-------|-------|---------|---------------|-----------------|-----------|-----------|
| Big-O | P2.1 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Arrays / lists / strings | P2.1 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Hash maps / sets | P2.1 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Stacks / queues | P2.2 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Searching / sorting | P2.2 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Linked lists | P2.2 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Recursion | P2.2 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Two pointers / sliding window / prefix sums | P2.3 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Trees / BST | P2.3 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Heaps / priority queues | P2.4 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Graphs / BFS / DFS / topological sort | P2.4 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Greedy / intervals | P2.5 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| LRU / caching | P2.5 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |
| Tries / top-k / nearest neighbour | P2.5 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | 0/5 | | |

## Revision due
- (topic, date)

## Decisions (ADR index)
- 2026-11-27: Dec 4 deadline-er jonno 12-week roadmap theke 7-day thin-slice sprint + Phase 2 depth plan-e switch.
- 2026-11-27: DSA practice + AWS production (CloudFront, ECS, SQS, VPC, CloudWatch, CI/CD) Phase 2-te shift.
- 2026-11-27: `dsa/` = documentation (kothay/keno), `dsa-notebook/` = scratch implementation + problem practice.

## Session log
- 2026-10-02: Project setup, roadmap review, repo structure.
- 2026-11-27: Deadline (Dec 4 joining) fix, 7-day sprint plan. Repo check: shudhu structure, code nai. `dsa/` record, wallpaper, PROGRESS.md repo-te sync. Milestone table sprint date-e, Phase 2 (DSA + AWS) plan add.
