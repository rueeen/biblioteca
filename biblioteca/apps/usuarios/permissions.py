from rest_framework.permissions import BasePermission, SAFE_METHODS
COORDINACION={'COORDINADOR','ADMIN_SEDE','SUPER_ADMIN'}
def in_groups(user,names): return bool(user and user.is_authenticated and (user.is_superuser or user.groups.filter(name__in=names).exists()))
class IsCoordenadorOrAdmin(BasePermission):
    def has_permission(self,request,view): return in_groups(request.user, COORDINACION)
class IsOwnerOrReadOnly(BasePermission):
    def has_object_permission(self,request,view,obj):
        if request.method in SAFE_METHODS: return True
        return getattr(obj,'creado_por_id',None)==getattr(request.user,'id',None) or in_groups(request.user, COORDINACION)
class IsDocenteOrHigher(BasePermission):
    def has_permission(self,request,view): return in_groups(request.user, {'DOCENTE',*COORDINACION})
