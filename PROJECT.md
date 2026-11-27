# EduStream AI — Project Context

Last updated: 2026-11-27

## Ki banacchi
Video-based learning platform: course/lesson/enrollment backend (Django + DRF), video upload → FFmpeg → HLS streaming, transcript-based AI tutor (RAG), AWS-e deploy. Goal: Sahariar-ke senior Python backend + AI engineer level-e niye jawa.

- Repo: `D:\Edustream-ai` → `github.com/SahariarIslm/edustream-ai`
- Progress + plan: `PROGRESS.md` (source of truth)
- DSA decision record: `dsa/DSA_LOG.md` → `dsa/EduStream_DSA_Record.pdf`
- Wallpaper: `docs/edustream_sprint_wallpaper_4k.png`

## Deadline
**Dec 3, 2026-er moddhe 6 milestone-er thin slice complete — non-negotiable.** Dec 4 new office joining. Full effort, kintu 7 hrs ghum rakhbo (ghum chhara shekha mone thake na, ar Dec 4-e fresh thakte hobe).

## Learner profile
- Strong: PHP, Laravel, JavaScript/TypeScript, React/Next.js, Docker, AWS (SAA certified)
- Python: syntax jana (kichu problem solving)
- Notun: Python OOP, Python project setup (venv/pip/pyproject/pytest), Django, FastAPI, Celery, FFmpeg, RAG

## Teaching rule: shob shomoy PHP/Laravel-er sathe compare kore bujhabe
Protita notun Python concept, Django/FastAPI feature ba tool shekhanor shomoy:
1. **Age PHP/Laravel-e eta ki** sheta bolo (ami ja already jani).
2. **Tarpor Python/Django/FastAPI-te eta ki**, side-by-side.
3. **Kothay mile na** sheta alada kore bolo — trap/difference shobcheye important.
4. Possible hole chhoto table ba 2-column code comparison dao.

Niche reference mapping. Shekhar shomoy eta extend korbe.

### Python vs PHP (language)
| PHP | Python | Difference / trap |
|---|---|---|
| `$var` | `var` | `$` nai, type dynamic, kintu type hints use korbo |
| `{ }` block, `;` | indentation, no `;` | Indentation-i syntax |
| `array` (list + map ekshathe) | `list`, `dict`, `tuple`, `set` | Alada type, alada Big-O |
| `null` | `None` | `is None` diye check, `== None` na |
| `"Hi {$name}"` | `f"Hi {name}"` | f-string |
| `array_map`, `array_filter` | list comprehension | `[x*2 for x in xs if x > 0]` |
| `try / catch` | `try / except / finally` | `except ValueError as e` |
| `namespace` + `use` | package folder + `import` | Folder-e `__init__.py`, import path = folder path |
| Composer, `vendor/` | pip, venv (`.venv/`) | venv-e interpreter-o thake, activate korte hoy |
| `composer.json` | `pyproject.toml` | |
| PHPUnit | pytest | Plain `assert`, fixtures = setUp/factories |
| `===` strict compare | `==` value, `is` identity | Python-e loose type juggling nai (`"1" == 1` False) |

### Python OOP vs PHP OOP
| PHP | Python | Difference / trap |
|---|---|---|
| `__construct()` | `__init__(self)` | `self` protita method-e explicitly first parameter |
| `$this->name` | `self.name` | |
| `private` / `protected` | `__name` / `_name` (convention) | Real enforcement nai; `_` = "internal" |
| `static` property | class attribute | Mutable class attribute (list) shob instance share kore — trap |
| `static function` | `@staticmethod` / `@classmethod` | `@classmethod` `cls` pay — factory method (Laravel `Model::create()` er moto) |
| getter/setter, Laravel accessor | `@property` | Attribute-er moto access, method-er moto logic |
| `__toString()` | `__str__` / `__repr__` | `__repr__` debugging-er jonno |
| `==` object (property compare) | `__eq__` define korte hoy | Na korle identity compare |
| — | `__hash__` | `set`/`dict` key hote hole lage |
| `extends`, `parent::` | `class B(A)`, `super()` | Python-e multiple inheritance + MRO |
| `trait` | mixin class (multiple inheritance) | |
| `interface`, `abstract class` | `abc.ABC` + `@abstractmethod`, `typing.Protocol` | Protocol = duck typing interface |
| Constructor property promotion (PHP 8) | `@dataclass` | `__init__`, `__repr__`, `__eq__` auto; mutable default-e `field(default_factory=list)` |
| `class X extends Exception` | `class X(Exception)` | Base `EduStreamError` hierarchy |

### Django vs Laravel
| Laravel | Django | Note |
|---|---|---|
| `php artisan` | `python manage.py` | |
| Project → app/ | Project + multiple **apps** | Django app = feature module (courses, enrollments) |
| `routes/web.php`, `api.php` | `urls.py` | |
| Controller | View (function/class) | DRF-e ViewSet |
| Eloquent Model | Django Model (ORM) | |
| Migration (hand-written) | `makemigrations` (model theke auto-generate) + `migrate` | Model-i source of truth |
| `hasMany`, `belongsTo` | `ForeignKey`, `ManyToManyField`, `related_name` | |
| `with()` eager loading | `select_related` (FK/JOIN), `prefetch_related` (M2M/separate query) | N+1 fix |
| Form Request validation | DRF Serializer | Serializer = validation + transformation (API Resource + FormRequest ekshathe) |
| API Resource | DRF Serializer | |
| Middleware | Middleware | |
| Policy / Gate | DRF Permission class | |
| Sanctum / Passport | DRF TokenAuth / SimpleJWT | |
| `DB::transaction()` | `transaction.atomic()` | |
| `lockForUpdate()` | `select_for_update()` | |
| Factory + `RefreshDatabase` | pytest-django + fixtures / factory_boy | |
| Nova / Filament | Django Admin (built-in) | |
| `.env` + `config/` | `settings.py` (+ env vars) | |

### FastAPI vs Laravel
| Laravel | FastAPI | Note |
|---|---|---|
| Route closure / controller | Path operation function (`@app.get`) | |
| Form Request | Pydantic model | Type hints theke validation + docs auto |
| Service container / DI | `Depends()` | |
| API Resource | `response_model` | |
| Auto docs nai (Scribe lage) | OpenAPI/Swagger auto (`/docs`) | |
| Sync (PHP-FPM, request per process) | `async def` + event loop | I/O wait-e onno request handle kore |
| Queue (Horizon) | Celery + Redis (separate worker) | FastAPI nije queue na |
| Octane | Uvicorn (ASGI server) | |

## Session format
- Shuru: kon Phase/Day/Milestone-e achi.
- Protita feature: Implement → Explain → Break → Defend.
- Business logic-er full code na; hint + exercise; ami likhbo, review.
- Setup/tooling command shoja dewa jabe.
- Shesh: ki shikhlam, ki baki, next task, PROGRESS.md update.
