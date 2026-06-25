from django.contrib.postgres.fields import ArrayField
from django.contrib.postgres.indexes import GinIndex
from django.contrib.postgres.search import SearchVectorField
from django.db import models
from django.utils.text import slugify
from biblioteca.apps.academico.models import Carrera, Sede
class Autor(models.Model):
    nombre_completo=models.CharField(max_length=180); rut=models.CharField(max_length=12,unique=True,null=True,blank=True); email=models.EmailField(blank=True)
    sede=models.ForeignKey(Sede,on_delete=models.PROTECT); carrera=models.ForeignKey(Carrera,on_delete=models.PROTECT); anio_egreso=models.PositiveIntegerField()
    def __str__(self): return self.nombre_completo
class Profesor(models.Model):
    nombre_completo=models.CharField(max_length=180); grado_academico=models.CharField(max_length=120,blank=True); especialidad=models.CharField(max_length=160,blank=True); sede=models.ForeignKey(Sede,on_delete=models.PROTECT); activo=models.BooleanField(default=True)
    def __str__(self): return self.nombre_completo
class Tesis(models.Model):
    class Estado(models.TextChoices): REVISION='REVISION','En revisión'; APROBADA='APROBADA','Aprobada'; RECHAZADA='RECHAZADA','Rechazada'; ARCHIVADA='ARCHIVADA','Archivada'
    titulo=models.CharField(max_length=300,db_index=True); resumen=models.TextField(); palabras_clave=ArrayField(models.CharField(max_length=80),default=list,blank=True)
    archivo_pdf=models.FileField(upload_to='tesis/pdfs/%Y/%m/'); portada_imagen=models.ImageField(upload_to='tesis/portadas/%Y/%m/',blank=True,null=True)
    carrera=models.ForeignKey(Carrera,on_delete=models.PROTECT,related_name='tesis'); sede=models.ForeignKey(Sede,on_delete=models.PROTECT,related_name='tesis')
    autores=models.ManyToManyField(Autor,related_name='tesis',blank=True); profesor_guia=models.ForeignKey(Profesor,on_delete=models.PROTECT,related_name='tesis_guiadas')
    anio_defensa=models.PositiveIntegerField(); fecha_subida=models.DateTimeField(auto_now_add=True); estado=models.CharField(max_length=10,choices=Estado.choices,default=Estado.REVISION)
    visitas=models.PositiveIntegerField(default=0); descargas=models.PositiveIntegerField(default=0); es_publica=models.BooleanField(default=True); slug=models.SlugField(max_length=340,unique=True,blank=True)
    search_vector=SearchVectorField(null=True,editable=False)
    creado_por=models.ForeignKey('auth.User',on_delete=models.SET_NULL,null=True,blank=True,related_name='tesis_creadas')
    class Meta: indexes=[GinIndex(fields=['palabras_clave']), GinIndex(fields=['search_vector'])]; ordering=['-fecha_subida']
    def save(self,*args,**kwargs):
        if not self.slug: self.slug=slugify(self.titulo)[:320]
        super().save(*args,**kwargs)
    def __str__(self): return self.titulo
class SandboxProyecto(models.Model):
    class EstadoDemo(models.TextChoices): ACTIVA='ACTIVA','Activa'; INACTIVA='INACTIVA','Inactiva'; MANTENIMIENTO='MANTENIMIENTO','Mantenimiento'
    tesis=models.OneToOneField(Tesis,on_delete=models.CASCADE,related_name='sandbox'); url_demo=models.URLField(); url_repositorio=models.URLField(blank=True); descripcion_tecnica=models.TextField(); stack_tecnologico=models.CharField(max_length=250)
    estado_demo=models.CharField(max_length=15,choices=EstadoDemo.choices,default=EstadoDemo.ACTIVA); fecha_ultima_verificacion=models.DateTimeField(null=True,blank=True); screenshot_preview=models.ImageField(upload_to='tesis/sandbox/%Y/%m/',blank=True,null=True)
    instrucciones_uso=models.TextField(blank=True); credenciales_demo=models.JSONField(null=True,blank=True)
class EstadisticaAcceso(models.Model):
    class Tipo(models.TextChoices): VISTA='VISTA','Vista'; DESCARGA='DESCARGA','Descarga'; SANDBOX_CLICK='SANDBOX_CLICK','Click sandbox'
    tesis=models.ForeignKey(Tesis,on_delete=models.CASCADE,related_name='estadisticas'); ip_hash=models.CharField(max_length=64); tipo=models.CharField(max_length=20,choices=Tipo.choices); timestamp=models.DateTimeField(auto_now_add=True); carrera_visitante=models.ForeignKey(Carrera,on_delete=models.SET_NULL,null=True,blank=True)
