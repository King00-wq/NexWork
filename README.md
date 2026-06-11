# NexWork

A portfolio-grade freelance hiring platform built with Django 5, PostgreSQL, TailwindCSS, and HTMX.

## Stack

- **Backend**: Django 5, PostgreSQL
- **Frontend**: Custom TailwindCSS design system, HTMX for micro-interactions
- **Media**: Cloudinary (production), local filesystem (development)
- **Deployment**: Render (web + managed PostgreSQL)
- **Static files**: WhiteNoise

---

## Local setup

### 1. Clone and create virtual environment

```bash
git clone https://github.com/yourusername/nexwork.git
cd nexwork
python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements/development.txt
```

### 3. Configure environment

```bash
cp .env.example .env
# Edit .env — set SECRET_KEY, DATABASE_URL, and optionally Cloudinary credentials
```

Generate a secret key:
```bash
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

### 4. Create PostgreSQL database

```bash
createdb nexwork
```

### 5. Run migrations

```bash
python manage.py migrate
```

### 6. Seed skills

```bash
python manage.py seed_skills
```

### 7. Create a superuser

```bash
python manage.py createsuperuser
```

### 8. Run the development server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000` — you should see the login page.

---

## Project structure

```
nexwork/
├── config/              Django project config + split settings
├── apps/
│   ├── accounts/        Auth: register, login, logout
│   ├── profiles/        Freelancer + client profiles, portfolio, skills
│   ├── jobs/            Job listings, applications, saved jobs
│   ├── social/          Feed, posts, likes, comments
│   ├── search/          Full-text search across jobs/users/skills
│   ├── dashboard/       Role-aware dashboard with stats
│   └── notifications/   Database-backed notifications + HTMX badge
├── static/css/main.css  Complete dark design system
├── templates/           All HTML templates
├── Procfile             Gunicorn for Render
└── render.yaml          Render deployment manifest
```

---

## Deploying to Render

1. Push to GitHub.
2. Create a new **Web Service** on Render, connect the repo.
3. Render will auto-detect `render.yaml` and create the web service + PostgreSQL database.
4. Add Cloudinary env vars (`CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`, `CLOUDINARY_API_SECRET`) in the Render dashboard under **Environment**.
5. Deploy — Render runs migrations and `collectstatic` automatically via `buildCommand`.

---

## Key design decisions

| Decision | Rationale |
|---|---|
| `CustomUser` from day one | Avoids painful auth model swaps after migrations |
| UUID primary keys | No sequential IDs in URLs; ready for future API exposure |
| Single `role` field | Simpler than proxy models; enforced in views |
| HTMX only for micro-interactions | Like buttons, save toggle, notification badge — not full navigation |
| Split settings | `base.py` → `development.py` / `production.py` |
| WhiteNoise | Zero-config static serving on Render without a CDN |
| `select_related` / `prefetch_related` | Prevents N+1 on feed and job list views by default |
