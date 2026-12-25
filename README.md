# Library Management System

A local Django catalogue and staff-admin demonstration. Book records have titles, authors, ISBNs and availability. Staff can manage books and user profiles through Django admin, including manually associating borrowed books. This prototype does not implement automated checkout, due dates or reminders.

## Run locally

Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export DJANGO_SECRET_KEY="replace-with-a-long-unique-local-secret"
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 127.0.0.1:8000
```

Use a unique local secret to preserve sessions across restarts. Without it, settings generate an ephemeral random key. Debug mode defaults off; use `DJANGO_DEBUG=1` only for local debugging.

- Catalogue: http://127.0.0.1:8000/ or /books/
- Staff-only profiles: /profiles/ (sign in through Django admin)
- Administration: /admin/

Fresh runs use ignored `local.sqlite3`. The historical tracked database is not loaded, migrated or inspected by these steps. Do not use real patron data in a public repo; its owner should review the historical database separately.

## Tests

```bash
python manage.py test library
python manage.py makemigrations --check --dry-run
```

Tests use an isolated synthetic database. The included initial migration supports clean setup. This is not a production deployment: add an externally managed secret, a production WSGI server, HTTPS, proper host configuration, backups and privacy review before exposing it. GitHub Pages cannot run Django.
