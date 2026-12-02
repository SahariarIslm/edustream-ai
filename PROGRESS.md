# EduStream AI — Progress Tracker

Last updated: 2026-11-29

## Context (source of truth — ager 12-week plan-er upore eta prioritize hobe)
- **Phase 1 — Sprint:** Fri Nov 27 → Thu Dec 3 (7 din). Dec 4 new office-e joining.
- Sprint goal: shob 6 milestone-er **thin slice** — end-to-end working demo.
- **2026-11-28 re-plan (Plan B):** M1 Day 1-e shesh hoyni (setup-e beshi somoy). M1 Sat Nov 28 porjonto extend, M2 puro 2 din pabe, baki milestone 1 din pichhabe. **M6 cut hobe na** — protidin **+1 hr "M6 track"** kore AWS/deploy prep age theke korbo, final deploy Thu Dec 3 rat-e.
- Sprint-e **DSA practice nai**. Shudhu code-e newa data structure/algorithm decision `dsa/DSA_LOG.md`-e log hobe (kothay, kon method/route, keno).
- Sprint-e AWS = **minimum deploy** (EC2 + S3, RDS optional). Baki AWS/production Phase 2-te.
- **Phase 2 — Depth:** Dec 5 → Feb 21 (~11 weeks, job-er pasha-pashi ~10–12 hrs/week). DSA mastery + AWS production + Break/Defend depth.
- Time budget (sprint): ~13 hrs/day (12 + 1 hr M6 track), **7 hrs ghum (non-negotiable)** — beshi kaj ghum kete na.
- **Hard stop: Thu Dec 3, 10 PM.** M6 deploy tokhono na hole → Dec 5–6 weekend-e (P2.1 shuru-te) finish. Dec 4-e fresh thaka priority.
- Pichhiye porle: M6 cut/shift hobe, M4/M5 na.
- Wallpaper: `docs/edustream_sprint_wallpaper_4k.png`.
- **Frontend = React** (Vite + React + TS, `frontend/`). Sprint-e minimum: M4 HLS player (`hls.js`), M5 "Ask this video" UI. Node.js install M4 (Wed Dec 2)-er age. Detail: `PROJECT.md` → Frontend.
- **Docker Desktop** install M3 (Tue Dec 1)-er age (WSL2 + restart lagte pare).
- Starting point: Python syntax jana (kichu problem solving korechi), kintu **Python OOP ar Python project setup (venv, pip, pyproject.toml, pytest, package structure) ekdom notun**. Strong: PHP/Laravel, JavaScript, Docker. Day 1: setup walkthrough Composer/npm analogy diye, tarpor PHP OOP analogy diye Python OOP crash course (~2 hr, alada kore — merge kora hobe na, Sahariar-er decision).
- **Teaching rule:** protita concept PHP vs Python, Python OOP vs PHP OOP, Django/FastAPI vs Laravel compare kore bujhabe (age PHP-te ki, tarpor Python-e ki, tarpor kothay mile na). Mapping table: `PROJECT.md`.
- **2026-11-28 decision: depth > deadline.** Personal learning project — bhalo kore shikha age, timeline pichale pichabe. Sprint date-gulo ekhon **target**, non-negotiable na. Protita topic-e full format (nije likhbe → Break → Defend). Dec 4-er por ~10–12 hr/week-e baki milestone cholbe.

## Current position
- Sun Nov 29 (sprint Day 3) — Milestone 1 (Python + OOP), Part 2 (OOP crash course), Topic 6 (inheritance/super/MRO). Plan B-er target theke ~2 din pichhe; depth > deadline decision onujayi cholche.

## Milestone status (Plan B — 2026-11-28)
| # | Milestone | Date | Sprint scope (thin slice) | +1 hr M6 track (oi din) | Status |
|---|-----------|------|---------------------------|-------------------------|--------|
| 1 | Python + OOP | Fri Nov 27 – Sat Nov 28 | Course/Lesson/Student/Enrollment, exceptions, EnrollmentService, 8+ tests | — | In progress |
| 2a | Django + DRF I | Sun Nov 29 | Models, migrations, ORM, auth, Course/Lesson/Enrollment CRUD + enroll API | AWS account check, IAM user (no root), billing alarm, S3 bucket | Not started |
| 2b | Django + DRF II | Mon Nov 30 | Roles/permissions, pagination, progress API, N+1 fix, CORS, API tests | Settings env theke (`.env` pattern), Django Dockerfile | Not started |
| 3 | FastAPI + microservices | Tue Dec 1 | FastAPI service, Pydantic, Django ↔ FastAPI HTTP, Docker Compose, Redis + Celery, health checks | README skeleton + architecture diagram draft | Not started |
| 4 | Video + streaming | Wed Dec 2 | Upload → Celery → FFmpeg → HLS 360p/720p → React player (`hls.js`) | EC2 launch + security group + Docker install (test) | Not started |
| 5 | LLM + RAG | Thu Dec 3 (din) | Whisper transcript, chunking, pgvector, "Ask this video" with timestamps (React UI) | — | Not started |
| 6 | AWS + production | Thu Dec 3 (rat, ~3 hr, hard stop 10 PM) | Compose on EC2 + S3 media, env/secrets, README + diagram final, public URL | — | Not started |

Protidin: 30 min self-quiz (Explain/Defend).

## Phase 2 — Dec 4-er pore (DSA + AWS + depth)
Budget: weekday ~1–1.5 hr, weekend 4–5 hr (~10–12 hrs/week). Prothom shoptah halka — new job onboarding age. M6 sprint-e shesh na hole P2.1-er prothom weekend-e (Dec 5–6).

| Block | Dates | DSA (8-step mastery) | AWS / production | Depth (Break → Defend) |
|-------|-------|----------------------|------------------|------------------------|
| P2.1 | Dec 5–13 | Big-O, arrays/strings, hash maps/sets | — (rest + onboarding; M6 baki thakle eta) | M1 code Break: None, empty, huge input |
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
- 2026-11-27: M1 Part 1 — Python 3.13.17 (Install Manager, `py -V:3.13`), `.venv` (milestone-wise), `pyproject.toml` (setuptools, `[dev]` extra, src layout, pytest config), `src/edustream/__init__.py`, editable install, `tests/test_smoke.py` → 1 passed. `.gitignore`-e `*.egg-info/`.
- 2026-11-28: Part 2 Topic 1–4 (class/self, instance vs class attribute, `_private` + `@property`) — scratch/oop_01–03.
- 2026-11-29: Topic 5 (`__repr__`/`__eq__`/`__hash__`) — scratch/oop_04. Entity vs Value Object concept.

## In progress
- M1 Part 2: Topic 6–10 (inheritance/MRO, abc, classmethod/staticmethod, dataclass, custom exceptions)

## Next task
- Part 3: `Course` + `Lesson` dataclass → `add_lesson()` duplicate order check (DSA log #1) → `Student`, `Enrollment`, exceptions, `EnrollmentService` → 8+ tests
- Part 4: review, quiz, git commit + push

## Weak areas (interview / concept)
- venv-ke "security" bolechilo — venv = dependency/version isolation, security boundary na (security → Docker/container/OS user). venv interpreter copy na, `pyvenv.cfg` `home` base Python-e point kore.
- `pip install .` vs `pip install -e .` (editable) jana chilo na.
- `-> bool` hint diye `str` ("True"/"False") return — type hint runtime-e enforce hoy na; non-empty string truthy. `is_*` method = bool, formatting caller-er kaj.
- Break/Defend/prediction step skip korar tendency — format follow korte hobe.
- Laravel `$a->is($b)` = object reference bolechilo — asholei primary key + table + connection compare kore (reference = `===`). Entity = id diye equality, Value Object = shob value diye + immutable.
- Mutable field diye hash → set-e object "harano" (`in` False). Hash field immutable hote hobe.
- `hash(a, b)` na, `hash((a, b))` tuple.
- Shell: bhul folder theke `pip install -e .` (cwd check), PowerShell-e unclosed quote → `>>`.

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
- 2026-11-27: Frontend React (Vite + TS) — plain HTML player na. Sprint-e shudhu M4 player + M5 ask UI; Redux sprint-e na.
- 2026-11-27: Python 3.13 (3.15 latest na) — AI/DB library wheel compatibility. venv milestone-wise (repo root-e ekta na) — dependency isolation per service.
- 2026-11-27: Part 2 OOP crash course alada thakbe (Part 3-e merge proposal reject).
- 2026-11-28: **Depth > deadline** — timeline pichale pichabe, full topic format (lite mode reject).
- 2026-11-28: **Plan B** — M1 Sat porjonto, M2 2 din (Sun–Mon), M3 Tue, M4 Wed, M5 Thu din, M6 Thu rat. Protidin +1 hr M6 track. Hard stop Thu 10 PM; baki thakle Dec 5–6.

## Session log
- 2026-10-02: Project setup, roadmap review, repo structure.
- 2026-11-27: Deadline (Dec 4 joining) fix, 7-day sprint plan. Repo check: shudhu structure, code nai. `dsa/` record, wallpaper, PROGRESS.md repo-te sync. Milestone table sprint date-e, Phase 2 (DSA + AWS) plan add. Frontend = React decision. M1 Part 1 setup complete (Python install theke pytest green). Defend quiz: venv vs vendor, editable install.
- 2026-11-28: Day 2. M1 behind (~1 din) → Plan B re-plan + M6 track. Topic 1–4 done. Pace discussion → depth > deadline decision.
- 2026-11-29: Topic 5 done (repr/eq/hash, hash mutation Break, Entity vs Value Object Defend).
