# PokeDev

PokeDev is a Django web application for gamified developer portfolios. Developers get collectible futuristic cards with skills, projects, GitHub stats, badges, resume links, and level calculation. Recruiters can search and inspect unified profiles instead of jumping between LinkedIn, GitHub, resumes, and portfolio sites.

## Features

- Public premium landing page with Three.js background and animated developer cards
- Signup, login, logout, remember-me sessions, password reset views, CSRF protection, and Django password validation
- Mandatory Terms, Privacy, Rules, and Community Guidelines acceptance after signup
- Protected dashboard with profile completion, level, card preview, projects, skills, GitHub stats, activity, and notifications
- Editable developer profile with resume upload and pixel avatar selection by gender
- Project create, edit, delete, and list workflows
- Search by name, username, skills, tech stack, college, company, location, and language
- Detailed profile pages with about, skills, projects, badges, GitHub, portfolio, resume, and timeline sections
- Admin management for profiles, projects, skills, badges, approvals, and suspension state
- SQLite for development with a settings structure that can move to PostgreSQL

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_pokedev
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

Seeded sample users use the password:

```text
PokeDev@2026
```

## Project Structure

```text
pokedev/          Django project settings and root URLs
accounts/         Authentication forms, views, and URLs
developers/       Profiles, projects, badges, search, dashboard, admin, seed data
templates/        Reusable Django templates with inheritance
static/           Custom CSS, JavaScript, favicon, and UI assets
media/            Runtime uploads such as resumes and project images
```

## Production Notes

Set a real `SECRET_KEY`, turn `DEBUG` off, configure `ALLOWED_HOSTS`, use a production email backend, serve static/media through your deployment platform, and switch `DATABASES` to PostgreSQL when moving beyond local development.
