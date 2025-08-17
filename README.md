# Stealth Automation Platform (Django + Celery + Selenium + Chrome Extension)

This repo is a working scaffold for a stealth browser automation platform with:
- Django REST backend + Celery (Redis broker)
- Selenium (undetected-chromedriver) runner
- Chrome Extension (MV3) that can poll backend for jobs and act on pages

## Quickstart (local)
1) Create virtualenv, then:
   ```bash
   pip install -r backend/requirements.txt
   ```
2) Run Django:
   ```bash
   cd backend
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```
3) Run Celery (in a new terminal):
   ```bash
   cd backend
   celery -A server worker -l info
   ```
4) Load the Chrome extension:
   - Go to `chrome://extensions` → Enable Developer Mode → Load unpacked → select `extension/`.

Notes:
- Default DB is SQLite for simplicity. Switch to Postgres in `server/settings.py` when deploying.
- Configure proxies/accounts via Django admin (http://127.0.0.1:8000/admin/).
