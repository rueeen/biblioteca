# BiblioTesis Nacional

Backend Django REST Framework para una Biblioteca Nacional de Tesis de instituto técnico.

## Ejecutar

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
docker compose up -d db redis
python manage.py migrate
python manage.py runserver
```

Documentación OpenAPI: `/api/docs/`.
