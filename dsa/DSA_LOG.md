# EduStream AI — DSA Usage Record

Project-er kothay, kon route/method-e, kon data structure ba algorithm use hocche ar keno. Eta chronological record. Notun algorithm implement hole niche Section 3-e notun entry jog hobe, tarpor PDF abar build hobe.

- Source of truth: `dsa/DSA_LOG.md` (ei file). PDF ta ei file theke generate hoy.
- Started: 2026-11-27
- Status legend: **PLANNED** = roadmap-e ache, ekhono code hoyni. **IMPLEMENTED** = code + test ache. **REVISED** = pore bodlano hoyeche (karon shoho).

## 1. Protita entry-r format

Protita algorithm/data structure use-er jonno ei field gulo thakbe:

| Field | Ki likhte hobe |
|---|---|
| Date | Kobe implement holo |
| Milestone | M1–M6 |
| Location | File path + class/method, ba API route (e.g. `POST /api/v1/courses/{id}/enroll`) |
| Problem | Ki shomossha solve korchi |
| Choice | Kon data structure / algorithm |
| Why | Keno eta, project-er context-e |
| Complexity | Time + space Big-O |
| Alternatives | Ar ki option chhilo, keno nilam na (trade-off) |
| Tests | Kon test file/case eta prove kore |
| Interview angle | Interview-e eta niye ki proshno ashte pare |

## 2. Planned usage map (roadmap theke)

Ei table ta plan. Location gulo provisional, implement korar por Section 3-e actual path likha hobe.

| # | Milestone | Planned location | Data structure / algorithm | Keno |
|---|---|---|---|---|
| P1 | M1 | `EnrollmentService.enroll()` | Hash set of (student_id, course_id) | Duplicate enrollment O(1)-e dhora |
| P2 | M1 | `Course.lessons` ordering | List + sort by `order` key | Lesson sequence maintain kora |
| P3 | M2 | `GET /api/v1/courses/` | Cursor vs offset pagination | Boro table-e offset O(n) skip cost |
| P4 | M2 | Course list serializer | `prefetch_related` (hash join in Python) | N+1 query fix |
| P5 | M2 | Progress tracking | Dict lookup by lesson_id | Completed lesson O(1) check |
| P6 | M3 | Course prerequisites | Graph + topological sort (Kahn's algorithm) | Prerequisite order, cycle detection |
| P7 | M3 | Inter-service calls | Idempotency key set + exponential backoff | Retry-te duplicate side effect thamano |
| P8 | M4 | Upload → transcode pipeline | Bounded queue (producer-consumer) | Worker overload thamano |
| P9 | M4 | Duplicate upload check | Content hash (SHA-256) → dict | Ekoi video duibar transcode na kora |
| P10 | M4 | Transcode job | State machine (finite states) | Job status + failure recovery |
| P11 | M4 | Bitrate ladder | Greedy selection | Source resolution onujayi rendition bachai |
| P12 | M4 | Video seeking | Binary search on segment start times | Timestamp theke segment O(log n) |
| P13 | M4 | Playlist/metadata cache | LRU cache (OrderedDict / dict + doubly linked list) | Hot data memory-te, bounded size |
| P14 | M5 | Transcript chunking | Sliding window with overlap | Context na kete chunk banano |
| P15 | M5 | `POST /ai/videos/{id}/ask` | Cosine similarity + top-k with heap | O(n log k) retrieval |
| P16 | M5 | Vector search | Brute force vs ANN index (HNSW in pgvector) | Scale-e latency vs accuracy |
| P17 | M5 | Search autocomplete | Trie (prefix tree) | Prefix search O(L) |
| P18 | M6 | Production metrics | Cache hit rate, queue throughput measurement | Data structure choice validate kora |

## 3. Chronological log

Ekhono kono algorithm implement hoyni. Prothom entry ashbe Day 1 (M1)-e `EnrollmentService`-er duplicate check implement korar por.
