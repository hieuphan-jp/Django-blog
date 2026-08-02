from django.db.models.signals import post_save
from django.contrib.auth.models import User
from django.dispatch import receiver
from .models import Profile

@receiver(post_save, sender = User)
def create_save_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user = instance)

@receiver(post_save, sender=User)
def save_profile(sender, instance, **kwargs):
    instance.profile.save() 
    # truoc lanh save la 1 instance (ban ghi cua quan he)
    # instance thuoc user nhung co reverse_relation den profile (ban ghi) thuoc Profile