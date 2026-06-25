from rest_framework import serializers
from biblioteca.apps.academico.models import Region,Sede,Carrera
from .models import Autor,Profesor,Tesis,SandboxProyecto
class RegionSerializer(serializers.ModelSerializer):
    class Meta: model=Region; fields='__all__'
class SedeSerializer(serializers.ModelSerializer):
    class Meta: model=Sede; fields='__all__'
class CarreraSerializer(serializers.ModelSerializer):
    class Meta: model=Carrera; fields='__all__'
class AutorSerializer(serializers.ModelSerializer):
    class Meta: model=Autor; fields='__all__'
class ProfesorSerializer(serializers.ModelSerializer):
    class Meta: model=Profesor; fields='__all__'
class SandboxProyectoSerializer(serializers.ModelSerializer):
    class Meta: model=SandboxProyecto; fields='__all__'; read_only_fields=['fecha_ultima_verificacion']
class TesisSerializer(serializers.ModelSerializer):
    autores_detalle=AutorSerializer(source='autores',many=True,read_only=True); sandbox=SandboxProyectoSerializer(read_only=True)
    class Meta:
        model=Tesis; fields=['id','titulo','resumen','palabras_clave','archivo_pdf','portada_imagen','carrera','sede','autores','autores_detalle','profesor_guia','anio_defensa','fecha_subida','estado','visitas','descargas','es_publica','slug','sandbox']
        read_only_fields=['fecha_subida','visitas','descargas','slug']
