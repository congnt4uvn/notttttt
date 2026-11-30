# Plan: English Learning Website

Study English by **level** and **topic (title)**. A lesson must be **completed** to unlock the next one.

## 1. Tech Stack

| Layer | Tech |
|-------|------|
| UI | HTML5, CSS3, JavaScript, jQuery, AJAX (`$.ajax`), Bootstrap 5 |
| Backend | Python 3.11+, FastAPI, Uvicorn |
| Lesson storage | JSON files on disk |
| Text-to-Speech | `edge-tts` (free, good quality) or `gTTS`; cached MP3 files |
| Progress storage | Browser `localStorage` (phase 1) → JSON/SQLite per user (phase 2) |

## 2. Project Structure

```
studyEnglish/
├── PLAN.md
├── requirements.txt
├── backend/
│   ├── main.py                 # FastAPI app, mounts static + routers
│   ├── config.py               # paths, settings
│   ├── routers/
│   │   ├── lessons.py          # lesson APIs
│   │   ├── tts.py              # text-to-speech API
│   │   └── progress.py         # progress/unlock APIs
│   ├── services/
│   │   ├── lesson_service.py   # read JSON, build index
│   │   ├── tts_service.py      # generate + cache audio
│   │   └── progress_service.py # unlock logic
│   ├── schemas.py              # Pydantic models
│   └── data/
│       ├── lessons/
│       │   ├── a1/
│       │   │   ├── a1-01-greetings.json
│       │   │   └── a1-02-family.json
│       │   ├── a2/
│       │   └── b1/
│       ├── progress/           # user progress (phase 2)
│       └── audio_cache/        # generated mp3 (hash of text+voice)
└── frontend/
    ├── index.html              # home: choose level
    ├── lessons.html            # lesson list per level (locked/unlocked)
    ├── lesson.html             # lesson detail + exercises
    ├── css/style.css
    └── js/
        ├── api.js              # AJAX wrappers
        ├── progress.js         # progress helpers
        ├── audio.js            # play TTS audio
        ├── home.js
        ├── lessons.js
        └── lesson.js
```

## 3. Data Model

### Lesson JSON (`data/lessons/{level}/{id}.json`)

```json
{
  "id": "a1-01-greetings",
  "level": "A1",
  "order": 1,
  "title": "Greetings",
  "description": "Say hello and introduce yourself",
  "vocabulary": [
    { "word": "hello", "phonetic": "/həˈloʊ/", "meaning": "xin chào", "example": "Hello, my name is Anna." }
  ],
  "conversation": [
    { "speaker": "A", "text": "Hi, how are you?" },
    { "speaker": "B", "text": "I'm fine, thank you." }
  ],
  "sentences": [
    { "text": "Nice to meet you.", "meaning": "Rất vui được gặp bạn." }
  ],
  "exercises": [
    {
      "type": "multiple_choice",
      "question": "Choose the greeting:",
      "options": ["Goodbye", "Hello", "Sorry"],
      "answer": 1
    },
    { "type": "fill_blank", "question": "Nice to ___ you.", "answer": "meet" }
  ],
  "pass_score": 70
}
```

### Levels
`A1, A2, B1, B2, C1, C2` (start with A1–B1). Order inside a level is defined by `order`.

### Progress (phase 1, localStorage key `progress`)

```json
{
  "completed": { "a1-01-greetings": { "score": 90, "date": "2026-11-30" } }
}
```

## 4. Unlock Rules

- First lesson of the first level is always unlocked.
- A lesson is unlocked if the previous lesson (by `order`) is completed.
- First lesson of the next level unlocks when the last lesson of the previous level is completed.
- A lesson is "completed" when exercise score ≥ `pass_score`.
- Locked lessons are shown greyed with a lock icon and cannot be opened (UI check + backend check in phase 2).

## 5. Backend API (FastAPI)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/levels` | List levels with lesson counts |
| GET | `/api/lessons?level=A1` | Lesson summaries (id, title, order, description) |
| GET | `/api/lessons/{lesson_id}` | Full lesson JSON |
| POST | `/api/tts` | Body `{text, voice?, rate?}` → returns audio URL/MP3 |
| GET | `/api/tts/audio/{hash}.mp3` | Serve cached audio |
| POST | `/api/progress/complete` | Body `{lesson_id, score}` → saves, returns newly unlocked lesson (phase 2) |
| GET | `/api/progress` | Get completed lessons + unlocked IDs (phase 2) |

### TTS details
- Hash = `sha1(text + voice + rate)`; if `audio_cache/{hash}.mp3` exists, return it, otherwise generate.
- Limit text length (e.g. ≤ 500 chars) and validate input to prevent abuse.
- Use async generation (`edge-tts` is async).

### Backend notes
- Validate `lesson_id`/`level` against a whitelist regex (`^[a-z0-9-]+$`) to prevent path traversal.
- Enable CORS only if frontend is served from another origin; otherwise serve `frontend/` via `StaticFiles`.
- Cache lesson index in memory; reload on file change (or on startup).

## 6. Frontend Pages

1. **Home (`index.html`)** – Bootstrap cards for each level (A1…C2), with progress bar per level.
2. **Lesson list (`lessons.html?level=A1`)** – list/grid of lessons by title; badges: Locked / Unlocked / Completed (with score).
3. **Lesson (`lesson.html?id=...`)** – Bootstrap tabs:
   - **Vocabulary**: table/cards, 🔊 button per word.
   - **Conversation**: chat-bubble layout, 🔊 per line + "Play all".
   - **Sentences**: list with 🔊.
   - **Practice**: multiple choice / fill blank, submit → score → pass/fail modal.
   - On pass: save progress, show "Next lesson" button (unlocked).
4. Shared navbar, breadcrumb (Home > Level > Lesson), responsive layout.

### JS responsibilities
- `api.js`: `$.ajax` wrappers (`getLevels`, `getLessons`, `getLesson`, `tts`).
- `audio.js`: `playText(text)` → POST `/api/tts` → play via `new Audio(url)`; disable button while loading; cache URLs in a JS map.
- `progress.js`: read/write localStorage, `isUnlocked(lesson, allLessons)`, `markCompleted(id, score)`.
- Redirect to the lesson list if the user opens a locked lesson directly.

## 7. Implementation Steps

### Phase 1 – Setup
1. Create venv; `requirements.txt`: `fastapi`, `uvicorn[standard]`, `edge-tts`, `pydantic`.
2. Create folder structure; `main.py` with health route and static mount.
3. Run: `uvicorn backend.main:app --reload`.

### Phase 2 – Lesson API
4. Write 3–5 sample lesson JSON files (A1, A2).
5. Implement `lesson_service` + `/api/levels`, `/api/lessons`, `/api/lessons/{id}`.
6. Test with `/docs` (Swagger).

### Phase 3 – TTS API
7. Implement `tts_service` with caching; `/api/tts` + audio route.
8. Test with different text types (word, sentence, conversation line).

### Phase 4 – Frontend
9. Base layout with Bootstrap CDN + jQuery CDN, `style.css`.
10. Home page → levels via AJAX.
11. Lesson list with lock/unlock logic using `progress.js`.
12. Lesson page: tabs, audio buttons, exercises, scoring, completion.

### Phase 5 – Progress & Polish
13. Persist progress in localStorage; show progress bars.
14. Loading spinners, error toasts, mobile layout.
15. (Optional) User accounts + server-side progress (`/api/progress`), server-side unlock check.

### Phase 6 – Testing & Deploy
16. Backend tests with `pytest` + `TestClient` (lessons, TTS cache, path traversal).
17. Manual UI test: unlock chain A1-01 → A1-02 → … → A2-01.
18. Deploy: Docker image or `uvicorn` behind Nginx; persist `audio_cache/` volume.

## 8. Acceptance Criteria

- User can pick a level and see lessons by title in order.
- Only the first lesson is unlocked initially; others are locked.
- Passing a lesson's exercises unlocks the next lesson (including across levels).
- Lesson content loads from JSON files via API.
- Every vocabulary word, conversation line and sentence can be played as audio.
- Repeated audio requests are served from cache.
- Works on desktop and mobile.

## 9. Future Ideas

- Speaking practice (record + compare), listening-only exercises.
- Review/spaced repetition for vocabulary.
- Streaks, XP, badges.
- Admin page to add/edit lesson JSON.
