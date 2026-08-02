from django.db import models
from django.contrib.auth.models import User
from PIL import Image

# Create your models here.

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(default = 'default.jpg', upload_to='profile_pics')

    #Co cai nay thi khi truy van trong shell, hien thi kieu du lieu no se ra cai xau ben duoi
    def __str__(self):
        return f'{self.user.username} Profile'

    def save(self):
        super().save()
        #doanj super().save() la da luu vao CSDL roi

        #ben duoi chi la sua anh thoi

        img = Image.open(self.image.path)

        if img.height > 300 or img.width > 300:
            output_size = (300, 300)
            img.thumbnail(output_size)
            img.save(self.image.path)