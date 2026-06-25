from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import PerfilView, RegistroEstudianteView
urlpatterns=[path('login/',TokenObtainPairView.as_view()), path('refresh/',TokenRefreshView.as_view()), path('registro-estudiante/',RegistroEstudianteView.as_view()), path('perfil/',PerfilView.as_view())]
