from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import PerfilSerializer, RegistroEstudianteSerializer
class RegistroEstudianteView(generics.CreateAPIView):
    serializer_class=RegistroEstudianteSerializer; permission_classes=[permissions.AllowAny]
class PerfilView(APIView):
    permission_classes=[permissions.IsAuthenticated]
    def get(self,request): return Response(PerfilSerializer(request.user).data)
