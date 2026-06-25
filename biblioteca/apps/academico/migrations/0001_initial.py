from django.db import migrations, models
import django.db.models.deletion
class Migration(migrations.Migration):
    initial=True; dependencies=[]
    operations=[
        migrations.CreateModel(name='Region', fields=[('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('codigo',models.CharField(max_length=10,unique=True)),('nombre',models.CharField(max_length=120))], options={'ordering':['nombre']}),
        migrations.CreateModel(name='Sede', fields=[('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('nombre',models.CharField(max_length=120)),('region',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name='sedes',to='academico.region'))], options={'ordering':['nombre'],'unique_together':{('nombre','region')}}),
        migrations.CreateModel(name='Carrera', fields=[('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('nombre',models.CharField(max_length=160)),('carrera_tipo',models.CharField(choices=[('TEC','Técnica'),('PROF','Profesional'),('DIP','Diplomado')],max_length=5)),('area_conocimiento',models.CharField(choices=[('INFORMATICA','Informática'),('CONSTRUCCION','Construcción'),('GASTRONOMIA','Gastronomía'),('SALUD','Salud'),('ADMINISTRACION','Administración'),('OTRO','Otro')],max_length=30)),('sede',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name='carreras',to='academico.sede'))], options={'ordering':['nombre'],'unique_together':{('nombre','sede','carrera_tipo')}}),
    ]
