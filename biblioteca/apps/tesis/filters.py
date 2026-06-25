import django_filters
from django.contrib.postgres.search import SearchQuery, SearchRank
from .models import Tesis
class TesisFilter(django_filters.FilterSet):
    anio=django_filters.NumberFilter(field_name='anio_defensa')
    area_conocimiento=django_filters.CharFilter(field_name='carrera__area_conocimiento')
    palabras_clave=django_filters.CharFilter(method='filter_keywords')
    q=django_filters.CharFilter(method='filter_search')
    class Meta: model=Tesis; fields=['carrera','sede','anio','area_conocimiento','estado','es_publica']
    def filter_keywords(self,qs,name,value): return qs.filter(palabras_clave__overlap=[v.strip() for v in value.split(',') if v.strip()])
    def filter_search(self,qs,name,value):
        query=SearchQuery(value,config='spanish')
        return qs.annotate(rank=SearchRank('search_vector',query)).filter(search_vector=query).order_by('-rank')
