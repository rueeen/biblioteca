from django.apps import AppConfig
class TesisConfig(AppConfig):
    default_auto_field='django.db.models.BigAutoField'; name='biblioteca.apps.tesis'
    def ready(self): import biblioteca.apps.tesis.signals
