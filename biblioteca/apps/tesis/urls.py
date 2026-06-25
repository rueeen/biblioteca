from rest_framework.routers import DefaultRouter
from .views import *
router=DefaultRouter(); router.register('regiones',RegionViewSet); router.register('sedes',SedeViewSet); router.register('carreras',CarreraViewSet); router.register('autores',AutorViewSet); router.register('profesores',ProfesorViewSet); router.register('tesis',TesisViewSet); router.register('sandboxes',SandboxProyectoViewSet)
urlpatterns=router.urls
