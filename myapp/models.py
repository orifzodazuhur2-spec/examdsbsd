from django.db import models

class Authors(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    bio = models.CharField(max_length=255)
    avatar = models.ImageField(upload_to='myapp/', blank=True, null=True)

    def __str__(self):
        return f'{self.name}'

class Post(models.Model):
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='myapp/', blank=True, null=True)
    content = models.CharField(max_length=255, blank=True, null=True)
    author = models.ForeignKey(Authors, on_delete=models.CASCADE, blank=True, null=True, related_name='authors')

    def __str__(self):
        return f'{self.title}, {self.author}'