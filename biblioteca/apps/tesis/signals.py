from django.contrib.postgres.search import SearchVector
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Tesis
@receiver(post_save, sender=Tesis)
def update_search_vector(sender, instance, **kwargs):
    sender.objects.filter(pk=instance.pk).update(search_vector=SearchVector('titulo', weight='A', config='spanish') + SearchVector('resumen', weight='B', config='spanish'))
