import hashlib
from datetime import timedelta
from django.db.models import F, Count
from django.utils import timezone
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets, permissions, decorators, response, status
from rest_framework.filters import OrderingFilter, SearchFilter
from biblioteca.apps.academico.models import Region,Sede,Carrera
from biblioteca.apps.usuarios.permissions import IsDocenteOrHigher, IsOwnerOrReadOnly
from .filters import TesisFilter
from .models import Autor,Profesor,Tesis,SandboxProyecto,EstadisticaAcceso
from .serializers import *
def ip_hash(request):
    ip=request.META.get('HTTP_X_FORWARDED_FOR',request.META.get('REMOTE_ADDR','')).split(',')[0]
    return hashlib.sha256(ip.encode()).hexdigest()
class BaseCatalogViewSet(viewsets.ModelViewSet): permission_classes=[permissions.IsAuthenticatedOrReadOnly]
class RegionViewSet(BaseCatalogViewSet): queryset=Region.objects.all(); serializer_class=RegionSerializer
class SedeViewSet(BaseCatalogViewSet): queryset=Sede.objects.select_related('region'); serializer_class=SedeSerializer
class CarreraViewSet(BaseCatalogViewSet): queryset=Carrera.objects.select_related('sede','sede__region'); serializer_class=CarreraSerializer; filterset_fields=['sede','area_conocimiento','carrera_tipo']
class AutorViewSet(BaseCatalogViewSet): queryset=Autor.objects.select_related('sede','carrera'); serializer_class=AutorSerializer
class ProfesorViewSet(BaseCatalogViewSet): queryset=Profesor.objects.select_related('sede'); serializer_class=ProfesorSerializer; filterset_fields=['sede','activo']
class TesisViewSet(viewsets.ModelViewSet):
    queryset=Tesis.objects.select_related('carrera','sede','profesor_guia','creado_por').prefetch_related('autores')
    serializer_class=TesisSerializer; lookup_field='slug'; filter_backends=[DjangoFilterBackend,SearchFilter,OrderingFilter]; filterset_class=TesisFilter; search_fields=['titulo','resumen','palabras_clave']; ordering_fields=['fecha_subida','visitas','descargas','anio_defensa']
    def get_permissions(self):
        if self.action=='create': return [IsDocenteOrHigher()]
        if self.action in ['update','partial_update','destroy']: return [permissions.IsAuthenticated(), IsOwnerOrReadOnly()]
        return [permissions.IsAuthenticatedOrReadOnly()]
    def get_queryset(self):
        qs=super().get_queryset()
        if not self.request.user.is_authenticated or not self.request.user.groups.filter(name__in=['DOCENTE','COORDINADOR','ADMIN_SEDE','SUPER_ADMIN']).exists(): qs=qs.filter(es_publica=True,estado=Tesis.Estado.APROBADA)
        return qs
    def perform_create(self,serializer): serializer.save(creado_por=self.request.user)
    def retrieve(self,request,*args,**kwargs):
        obj=self.get_object(); Tesis.objects.filter(pk=obj.pk).update(visitas=F('visitas')+1); EstadisticaAcceso.objects.create(tesis=obj,ip_hash=ip_hash(request),tipo=EstadisticaAcceso.Tipo.VISTA); obj.refresh_from_db(); return response.Response(self.get_serializer(obj).data)
    @decorators.action(detail=True,methods=['post'])
    def descargar(self,request,slug=None):
        obj=self.get_object(); Tesis.objects.filter(pk=obj.pk).update(descargas=F('descargas')+1); EstadisticaAcceso.objects.create(tesis=obj,ip_hash=ip_hash(request),tipo=EstadisticaAcceso.Tipo.DESCARGA)
        url=obj.archivo_pdf.url if obj.archivo_pdf else None
        return response.Response({'url':url,'expires_in_seconds':900})
    @decorators.action(detail=False,methods=['get'])
    def destacadas(self,request):
        since=timezone.now()-timedelta(days=30); qs=self.get_queryset().filter(estadisticas__timestamp__gte=since,estadisticas__tipo='VISTA').annotate(vistas_mes=Count('estadisticas')).order_by('-vistas_mes')[:10]
        return response.Response(self.get_serializer(qs,many=True).data)
    @decorators.action(detail=False,methods=['get'])
    def recientes(self,request): return response.Response(self.get_serializer(self.get_queryset().order_by('-fecha_subida')[:12],many=True).data)
class SandboxProyectoViewSet(viewsets.ModelViewSet): queryset=SandboxProyecto.objects.select_related('tesis'); serializer_class=SandboxProyectoSerializer; permission_classes=[permissions.IsAuthenticatedOrReadOnly]
