import re
from django.contrib.auth.models import Group, User
from rest_framework import serializers
def validar_rut(rut):
    clean=re.sub(r'[^0-9kK]','',rut or '')
    if len(clean)<2: return False
    body,dv=clean[:-1],clean[-1].upper(); s=0; m=2
    for d in reversed(body): s+=int(d)*m; m=2 if m==7 else m+1
    expected=11-(s%11); expected='0' if expected==11 else 'K' if expected==10 else str(expected)
    return dv==expected
class RegistroEstudianteSerializer(serializers.ModelSerializer):
    rut=serializers.CharField(write_only=True); password=serializers.CharField(write_only=True,min_length=8)
    class Meta: model=User; fields=['username','email','first_name','last_name','rut','password']
    def validate_rut(self,value):
        if not validar_rut(value): raise serializers.ValidationError('RUT chileno inválido.')
        return value
    def create(self,data):
        data.pop('rut'); password=data.pop('password'); user=User.objects.create_user(**data,password=password); group,_=Group.objects.get_or_create(name='ESTUDIANTE'); user.groups.add(group); return user
class PerfilSerializer(serializers.ModelSerializer):
    roles=serializers.SerializerMethodField()
    class Meta: model=User; fields=['id','username','email','first_name','last_name','roles']
    def get_roles(self,obj): return list(obj.groups.values_list('name',flat=True))
