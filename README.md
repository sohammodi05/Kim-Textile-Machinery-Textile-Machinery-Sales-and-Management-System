# Kim Textile Machinery — Week 1 & Week 2

Django starter project with a responsive public company website and customer enquiry form.

## Windows PowerShell setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py check
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Website: http://127.0.0.1:8000/

Admin: http://127.0.0.1:8000/admin/

## Week 2 pages

- Home: `/`
- About: `/about/`
- Textile Machinery: `/textile-machinery/`
- Industrial Equipment: `/industrial-equipment/`
- Services: `/services/`
- Contact: `/contact/`
- Enquiry form: `/enquiries/`

Enquiries are stored in SQLite and can be reviewed in Django Admin.

## Before publishing

Replace all sample company/contact/service text with company-approved information and approved images. Replace the development `SECRET_KEY`, set `DEBUG = False`, configure `ALLOWED_HOSTS`, and use environment variables for secrets in production. Review the `.gitignore` before committing files.
