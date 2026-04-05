# SaathCare

A demand-validation MVP for remote care coordination, built with FastAPI, SQLModel, PostgreSQL, Jinja2 templates, Tailwind CSS, and Alpine.js.

## What is included

- Responsive landing pages: Home, How it works, Pricing, About, Contact, Waitlist, Consultation, Privacy, Terms
- Lead capture and consultation request forms
- Admin dashboard with login, lead filters, notes, status updates, CSV export, and analytics
- PostgreSQL database and Alembic migration setup
- Docker + docker-compose configuration for local development
- Email notification stubs using SMTP configuration
- UTM source capture and safe form handling

## Quick start

1. Copy `.env.example` to `.env` and update values.
2. Use the included Makefile for local setup or Docker.

```bash
make init
make run
```

or start with Docker:

```bash
docker compose up --build
```

3. Open the app at `http://localhost:8000`.
4. Admin panel at `http://localhost:8000/admin/login`.

## Sample admin credentials

- Username: `admin`
- Password: `admin123`

Update `ADMIN_USERNAME` and `ADMIN_PASSWORD` in `.env` before deployment.

## Local development without Docker

1. Install Python 3.11+
2. Create a virtual environment:

```bash
python -m venv .venv
source .venv/Scripts/activate   # Windows
pip install -r requirements.txt
```

3. Create a PostgreSQL database and update `DATABASE_URL` in `.env`.
4. Run migrations:

```bash
alembic upgrade head
```

5. Start the app:

```bash
uvicorn app.main:app --reload
```

## Deployment notes

- Use `DATABASE_URL` and `SECRET_KEY` from environment variables.
- Configure SMTP values to send transactional emails.
- The app is ready for platforms like Railway, Render, Fly.io, or AWS.

### Deploying to Render

1. Connect your repository to Render.
2. Use Docker as the service type.
3. Set `PORT`, `SECRET_KEY`, `DATABASE_URL`, `ADMIN_USERNAME`, `ADMIN_PASSWORD`, `ADMIN_EMAIL`, and SMTP values in the Render dashboard.
4. Render will build the Docker image and run the app using the `CMD` in `Dockerfile`.

### Production Docker

Build the container locally:

```bash
docker build -t saathcare .
```

Run with environment file:

```bash
docker run --env-file .env -p 8000:8000 saathcare
```

## Project structure

- `app/main.py` — FastAPI app entrypoint
- `app/routers` — public and admin routes
- `app/models` — database models
- `app/schemas` — request validation schemas
- `app/services` — auth, email, and startup helpers
- `app/templates` — Jinja2 page templates
- `app/static` — CSS assets
- `config/site.py` — brand copy, pricing, FAQs, testimonials
- `migrations` — Alembic migration setup

## Notes

- Email sending is disabled unless SMTP settings are configured.
- Admin route security is based on session cookies and environment-controlled credentials.
- The site is intentionally light on JavaScript and prioritises fast launch and conversion.
>>>>>>> master
