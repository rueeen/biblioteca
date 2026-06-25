from django.contrib import admin
from .models import Autor,Profesor,Tesis,SandboxProyecto,EstadisticaAcceso
admin.site.register([Autor,Profesor,Tesis,SandboxProyecto,EstadisticaAcceso])
