from django.utils import timezone
from config.celery import app
from .models import SandboxProyecto
@app.task
def verificar_sandbox(sandbox_id):
    sandbox=SandboxProyecto.objects.get(pk=sandbox_id); sandbox.fecha_ultima_verificacion=timezone.now(); sandbox.save(update_fields=['fecha_ultima_verificacion']); return sandbox.estado_demo
@app.task
def procesar_pdf_tesis(tesis_id):
    return {'tesis_id': tesis_id, 'status': 'queued_for_pdf_metadata_and_thumbnail_processing'}
