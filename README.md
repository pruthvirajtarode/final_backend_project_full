# Final Backend Project (Enhanced Starter)

Features:
- Django REST Framework APIs with Category, Entity, Comment models
- Filtering, searching, pagination, ordering
- Swagger UI (drf-yasg) and Redoc endpoints
- .env support using python-dotenv
- Example unit test
- Aggregate stats endpoint: `/api/entities/stats/`

## Quick start (local)

1. Unzip and enter folder:
```bash
unzip final_backend_project_full.zip
cd final_backend_project_full
```

2. Create and activate virtualenv
```bash
python3 -m venv venv
source venv/bin/activate   # windows: venv\Scripts\activate
```

3. Install
```bash
pip install -r requirements.txt
```

4. Copy `.env.example` to `.env` (optional edit)

5. Make migrations and migrate
```bash
python manage.py makemigrations
python manage.py migrate
```

6. Create superuser (optional)
```bash
python manage.py createsuperuser
```

7. Run server
```bash
python manage.py runserver
```

8. API endpoints:
- API root: `http://127.0.0.1:8000/api/`
- Swagger UI: `http://127.0.0.1:8000/swagger/`
- Entities: `http://127.0.0.1:8000/api/entities/`
- Entity stats: `http://127.0.0.1:8000/api/entities/stats/`

## Docker (optional)
Build and run with docker-compose:
```bash
docker-compose up --build
```

