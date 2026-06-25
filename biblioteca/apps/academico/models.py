from django.db import models
class Region(models.Model):
    codigo=models.CharField(max_length=10, unique=True); nombre=models.CharField(max_length=120)
    class Meta: ordering=['nombre']
    def __str__(self): return self.nombre
class Sede(models.Model):
    nombre=models.CharField(max_length=120); region=models.ForeignKey(Region,on_delete=models.PROTECT,related_name='sedes')
    class Meta: unique_together=('nombre','region'); ordering=['nombre']
    def __str__(self): return self.nombre
class Carrera(models.Model):
    class Tipo(models.TextChoices): TEC='TEC','Técnica'; PROF='PROF','Profesional'; DIP='DIP','Diplomado'
    class Area(models.TextChoices): INFORMATICA='INFORMATICA','Informática'; CONSTRUCCION='CONSTRUCCION','Construcción'; GASTRONOMIA='GASTRONOMIA','Gastronomía'; SALUD='SALUD','Salud'; ADMINISTRACION='ADMINISTRACION','Administración'; OTRO='OTRO','Otro'
    nombre=models.CharField(max_length=160); sede=models.ForeignKey(Sede,on_delete=models.PROTECT,related_name='carreras')
    carrera_tipo=models.CharField(max_length=5,choices=Tipo.choices); area_conocimiento=models.CharField(max_length=30,choices=Area.choices)
    class Meta: unique_together=('nombre','sede','carrera_tipo'); ordering=['nombre']
    def __str__(self): return f'{self.nombre} - {self.sede}'
