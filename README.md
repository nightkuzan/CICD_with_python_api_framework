# Python API CRUD Example Project

This repository demonstrates basic CRUD APIs using three popular Python frameworks:
- FastAPI (`fastapi_app`)
- Flask (`flask_app`)
- Django (`django_app`)

## Structure
- `fastapi_app/`: FastAPI CRUD example
- `flask_app/`: Flask CRUD example
- `django_app/`: Django CRUD example (see `django_app/README.md` for setup)

## CI/CD
GitHub Actions workflow is set up to:
- Check code formatting with **black** and **isort**
- Lint code with **flake8** and **pylint**
- Run tests (if present)

See `.github/workflows/python-ci.yml` for details.

## Quick Start

### FastAPI
```bash
cd fastapi_app
pip install -r requirements.txt
uvicorn main:app --reload
```

### Flask
```bash
cd flask_app
pip install -r requirements.txt
python app.py
```

### Django
See `django_app/README.md` for setup instructions.
```
