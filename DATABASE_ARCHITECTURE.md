# EduSphere — Ma'lumotlar Bazasi Arxitekturasi

> Maqsad: hozirgi frontend (localStorage/mock) loyihani real backend + DB ga o'tkazish uchun ma'lumotlar modeli.
> Asos: joriy kod (`js/core/store.js`, `js/data/mockData.js`, `js/modules/exams.js`, `pages/*.html`) dagi real ehtiyojlar.

## 1. Qisqa xulosa

- Hozirgi holat: barcha ma'lumot `localStorage`da (`edusphere_db_v7`) saqlanadi.
- Joriy entitylar: `users`, `notifications`, `examAttempts`.
- Kontent (test savollari, exam konfiguratsiyasi) hozir JS fayllarda hardcode.
- Tavsiya etilgan DB: **PostgreSQL** (relatsion, JSONB bilan moslashuvchan).
- Auth: parolni xom saqlamaslik, `password_hash` ishlatish.

## 2. Asosiy prinsiplarga

1. **User ma'lumotlari** va **exam kontenti** alohida bo'ladi.
2. **Attempt (urinish)** va **attempt javoblari** alohida jadvalga chiqadi (hisobot/analitika oson).
3. Kontent strukturasini bosqichma-bosqich normalizatsiya qilish mumkin:
   - MVP: `exam_sections/questions/options`ni JSONB bilan saqlash.
   - Keyin: to'liq normalizatsiya (alohida question/option jadvallar).
4. Barcha asosiy jadvallarda `created_at`, `updated_at` bo'ladi.
5. Soft delete kerak bo'lgan joylarda `deleted_at` (ixtiyoriy).

## 3. Entity Relationship (mantiqiy)

```text
users 1---* auth_sessions
users 1---* notifications
users 1---* exam_attempts
users 1---1 user_settings

exams 1---* exam_sections
exam_sections 1---* questions
questions 1---* question_options

exams 1---* exam_attempts
exam_attempts 1---* attempt_answers
questions 1---* attempt_answers (ixtiyoriy FK, snapshot bilan)
```

## 4. Jadvallar (tavsiya etilgan schema)

### 4.1. `users`
Foydalanuvchi profili va login ma'lumoti.

| Ustun | Tip | Majburiy | Izoh |
|---|---|---:|---|
| id | UUID (PK) | ha | `usr-...` dan migratsiya |
| full_name | VARCHAR(120) | ha | UI: `name` |
| handle | VARCHAR(50) | ha | unique, `@j_abdullayev` |
| email | VARCHAR(255) | yo'q | unique (nullable bo'lishi mumkin, telefon login bo'lsa) |
| phone | VARCHAR(32) | yo'q | unique, E.164 tavsiya (`+998...`) |
| password_hash | TEXT | yo'q | Telegram/OTP-only holatda bo'sh bo'lishi mumkin |
| role | VARCHAR(20) | ha | `student` (keyin `teacher`, `admin`) |
| avatar_text | VARCHAR(10) | yo'q | `JA` kabi initials |
| avatar_color | VARCHAR(20) | yo'q | `#FF5733` |
| avatar_photo_url | TEXT | yo'q | keyingi bosqich |
| level_label | VARCHAR(50) | yo'q | `B1 — Intermediate` |
| status | VARCHAR(20) | ha | `active`, `blocked`, `deleted` |
| joined_at | DATE | ha | ro'yxatdan o'tgan sana |
| last_login_at | TIMESTAMPTZ | yo'q |  |
| created_at | TIMESTAMPTZ | ha | default `now()` |
| updated_at | TIMESTAMPTZ | ha | default `now()` |

**Index/Constraint**
- `UNIQUE(handle)`
- `UNIQUE(email)` (where email is not null)
- `UNIQUE(phone)` (where phone is not null)
- `INDEX(role, status)`

### 4.2. `auth_sessions` (yoki refresh tokens)
Sessiya/token boshqaruvi.

| Ustun | Tip | Majburiy | Izoh |
|---|---|---:|---|
| id | UUID (PK) | ha |  |
| user_id | UUID (FK -> users.id) | ha |  |
| refresh_token_hash | TEXT | ha | token o'zi emas, hash |
| user_agent | TEXT | yo'q |  |
| ip_address | INET | yo'q |  |
| expires_at | TIMESTAMPTZ | ha |  |
| revoked_at | TIMESTAMPTZ | yo'q | logout/revoke |
| created_at | TIMESTAMPTZ | ha |  |

**Index**
- `INDEX(user_id)`
- `INDEX(expires_at)`

### 4.3. `otp_codes` (telefon login uchun)
Hozirgi demo SMS kod oqimini realga o'tkazish uchun.

| Ustun | Tip | Majburiy | Izoh |
|---|---|---:|---|
| id | UUID (PK) | ha |  |
| phone | VARCHAR(32) | ha |  |
| code_hash | TEXT | ha |  |
| purpose | VARCHAR(30) | ha | `login`, `register`, `verify` |
| expires_at | TIMESTAMPTZ | ha |  |
| consumed_at | TIMESTAMPTZ | yo'q |  |
| attempt_count | SMALLINT | ha | default 0 |
| created_at | TIMESTAMPTZ | ha |  |

**Index**
- `INDEX(phone, purpose, created_at DESC)`

### 4.4. `user_settings`
UI/notification sozlamalari (alohida saqlash qulay).

| Ustun | Tip | Majburiy | Izoh |
|---|---|---:|---|
| user_id | UUID (PK, FK -> users.id) | ha | 1:1 |
| theme | VARCHAR(10) | ha | `light` / `dark` |
| language | VARCHAR(10) | ha | default `uz` |
| notifications_enabled | BOOLEAN | ha | default true |
| email_notifications | BOOLEAN | ha | default false |
| sms_notifications | BOOLEAN | ha | default false |
| updated_at | TIMESTAMPTZ | ha |  |

### 4.5. `notifications`
Hozirgi `store.getNotificationsForCurrentUser()` logikasiga mos.

| Ustun | Tip | Majburiy | Izoh |
|---|---|---:|---|
| id | UUID (PK) | ha |  |
| user_id | UUID (FK -> users.id) | yo'q | aniq userga yuborilgan |
| target_role | VARCHAR(20) | yo'q | `student`/`teacher`/`admin` broadcast |
| type | VARCHAR(30) | ha | `system`, `exam_result`, `reminder` |
| title | VARCHAR(200) | ha |  |
| message | TEXT | ha |  |
| payload_json | JSONB | yo'q | qo'shimcha meta (examAttemptId va h.k.) |
| is_read | BOOLEAN | ha | default false |
| read_at | TIMESTAMPTZ | yo'q |  |
| created_at | TIMESTAMPTZ | ha | UI: "Hozirgina" o'rniga real vaqt |

**Constraint**
- `CHECK (user_id IS NOT NULL OR target_role IS NOT NULL)`

**Index**
- `INDEX(user_id, is_read, created_at DESC)`
- `INDEX(target_role, created_at DESC)`

## 5. Exam (kontent) modellari

> Hozir exam kontenti JS modullarda. DBga o'tishda 2 bosqich tavsiya qilinadi.

### 5.1. `exams` (katalog)
Imtihon kartasi/hub uchun.

| Ustun | Tip | Majburiy | Izoh |
|---|---|---:|---|
| id | VARCHAR(80) (PK) | ha | masalan `ielts-full`, `cefr-b1` |
| slug | VARCHAR(100) | ha | unique, URL/route uchun |
| title | VARCHAR(200) | ha |  |
| exam_family | VARCHAR(30) | ha | `ielts`, `cefr`, `topik`, `hsk`, ... |
| exam_type | VARCHAR(30) | ha | `mock`, `section`, `quiz` |
| level_code | VARCHAR(20) | yo'q | `A1`, `B1`, `Band`, `TOPIK1` |
| language | VARCHAR(20) | ha | `english`, `korean`, `chinese` |
| description | TEXT | yo'q |  |
| duration_minutes | INT | yo'q |  |
| is_active | BOOLEAN | ha | default true |
| sort_order | INT | ha | default 0 |
| meta_json | JSONB | yo'q | badge, scale, branding |
| created_at | TIMESTAMPTZ | ha |  |
| updated_at | TIMESTAMPTZ | ha |  |

**Index**
- `UNIQUE(slug)`
- `INDEX(exam_family, is_active, sort_order)`

### 5.2. `exam_sections`
Listening/Reading/Writing/Speaking bo'limlari.

| Ustun | Tip | Majburiy | Izoh |
|---|---|---:|---|
| id | UUID (PK) | ha |  |
| exam_id | VARCHAR(80) (FK -> exams.id) | ha |  |
| skill | VARCHAR(20) | ha | `listening`, `reading`, `writing`, `speaking` |
| title | VARCHAR(200) | ha |  |
| order_no | INT | ha |  |
| duration_minutes | INT | yo'q |  |
| instructions | TEXT | yo'q |  |
| config_json | JSONB | yo'q | audio url, passage meta, rubric |
| created_at | TIMESTAMPTZ | ha |  |

**Index**
- `UNIQUE(exam_id, order_no)`
- `INDEX(exam_id, skill)`

### 5.3. `questions` (MVP: JSONB bilan)
Savollarni tez migratsiya qilish uchun.

| Ustun | Tip | Majburiy | Izoh |
|---|---|---:|---|
| id | UUID (PK) | ha |  |
| section_id | UUID (FK -> exam_sections.id) | ha |  |
| order_no | INT | ha |  |
| q_type | VARCHAR(30) | ha | `mcq`, `gap_fill`, `writing`, `speaking_prompt` |
| prompt | TEXT | ha | savol matni |
| payload_json | JSONB | ha | options, correct answer, media, scoring |
| points | NUMERIC(6,2) | ha | default 1 |
| created_at | TIMESTAMPTZ | ha |  |

**`payload_json` misol (MCQ):**
```json
{
  "options": ["A", "B", "C", "D"],
  "correct_index": 2,
  "explanation": "..."
}
```

**Index**
- `UNIQUE(section_id, order_no)`
- `INDEX(section_id)`

> Keyingi bosqich (to'liq normalizatsiya): `question_options`, `question_answers` jadvallariga ajratish.

## 6. Attempt (natija) modellari

### 6.1. `exam_attempts`
Hozirgi `store.saveExamAttempt()` natijasining DB ko'rinishi.

| Ustun | Tip | Majburiy | Izoh |
|---|---|---:|---|
| id | UUID (PK) | ha | `exa-...` dan migratsiya |
| user_id | UUID (FK -> users.id) | ha |  |
| exam_id | VARCHAR(80) (FK -> exams.id) | yo'q | kontent DBga o'tgach majburiy qilish mumkin |
| exam_title_snapshot | VARCHAR(200) | ha | o'sha paytdagi nom |
| exam_type | VARCHAR(30) | ha | `cefr`, `ielts`, `lang_quiz` |
| skill | VARCHAR(20) | yo'q | `reading/listening/...` (section attempt bo'lsa) |
| status | VARCHAR(20) | ha | `in_progress`, `submitted`, `evaluated` |
| started_at | TIMESTAMPTZ | yo'q |  |
| submitted_at | TIMESTAMPTZ | ha | hozirgi `date` o'rniga aniq vaqt |
| duration_sec | INT | yo'q |  |
| total_questions | INT | yo'q |  |
| correct_count | INT | yo'q |  |
| score_pct | NUMERIC(5,2) | yo'q | 0-100 |
| overall_label | VARCHAR(50) | yo'q | `B1`, `Band 6.5`, `TOPIK 2` |
| overall_sub | VARCHAR(100) | yo'q | `Intermediate` |
| band_score | NUMERIC(3,1) | yo'q | IELTS uchun |
| result_json | JSONB | yo'q | section-wise breakdown, feedback |
| created_at | TIMESTAMPTZ | ha |  |

**Index**
- `INDEX(user_id, submitted_at DESC)`
- `INDEX(exam_id, submitted_at DESC)`
- `INDEX(user_id, exam_type, submitted_at DESC)`

### 6.2. `attempt_answers`
Har bir savol bo'yicha javob (analitika va review uchun).

| Ustun | Tip | Majburiy | Izoh |
|---|---|---:|---|
| id | UUID (PK) | ha |  |
| attempt_id | UUID (FK -> exam_attempts.id) | ha |  |
| question_id | UUID (FK -> questions.id) | yo'q | JS hardcode davrida null bo'lishi mumkin |
| question_ref | VARCHAR(120) | yo'q | eski JS ID/snapshot key |
| answer_json | JSONB | ha | tanlangan option, text, audio link |
| is_correct | BOOLEAN | yo'q |  |
| score_awarded | NUMERIC(6,2) | yo'q |  |
| max_score | NUMERIC(6,2) | yo'q |  |
| created_at | TIMESTAMPTZ | ha |  |

**Index**
- `INDEX(attempt_id)`
- `UNIQUE(attempt_id, question_id)` (question_id null bo'lmaganda)

## 7. localStorage -> DB migratsiya xaritasi

| Hozirgi (localStorage) | DB jadval | Izoh |
|---|---|---|
| `state.users[]` | `users` | `password` -> `password_hash` (reset/migration flow) |
| `state.notifications[]` | `notifications` | `time` matni -> `created_at` timestamp |
| `state.examAttempts[]` | `exam_attempts` | `date` -> `submitted_at` |
| `currentUserId` (session key) | `auth_sessions` | real token/session |
| `edusphere_theme_v1` | `user_settings.theme` | guest uchun localStorage qolishi mumkin |

## 8. API (keyingi bosqich) uchun minimal endpointlar

- `POST /api/auth/register`
- `POST /api/auth/login`
- `POST /api/auth/otp/send`
- `POST /api/auth/otp/verify`
- `GET /api/me` / `PATCH /api/me`
- `GET /api/notifications` / `POST /api/notifications/read-all`
- `GET /api/exams` / `GET /api/exams/:slug`
- `POST /api/exam-attempts` (start)
- `POST /api/exam-attempts/:id/submit`
- `GET /api/exam-attempts/my`

## 9. Bosqichma-bosqich joriy etish (tavsiya)

1. **Bosqich 1 (MVP backend):** `users`, `auth_sessions`, `notifications`, `exam_attempts`.
2. **Bosqich 2:** `user_settings`, `otp_codes`, `attempt_answers`.
3. **Bosqich 3:** exam kontentini JSdan DBga ko'chirish (`exams`, `exam_sections`, `questions`).
4. **Bosqich 4:** admin panel, role-based access (`teacher/admin`), audit log.

## 10. Muhim xavfsizlik eslatmalari

- Parollarni hech qachon plain text saqlamaslik (bcrypt/argon2).
- Frontendda faqat token saqlash, maxfiy biznes logika backendda.
- `role` tekshiruvi faqat frontendda emas, backend middleware orqali.
- PII (email/phone) uchun kirish huquqini cheklash va loglarda mask qilish.
- DB backup + migration versioning (masalan Prisma/Knex/Flyway).

---

**Holat:** bu hujjat boshlang'ich (v1) arxitektura. Keyingi qadamda shu asosda SQL migration (`001_init.sql`) yoki Prisma schema yozish mumkin.
