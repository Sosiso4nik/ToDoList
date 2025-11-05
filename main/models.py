from django.db import models
from django.urls import reverse

class Task(models.Model):
    
    name = models.CharField(max_length=50)
    slug = models.SlugField(amx_value=50, unique=True)
    description = models.TextField(max_length=150)
    update = models.DateTimeField(auto_created=True)
    end_date = models.DateTimeField()
    
    class Meta:
        ordering = ('name',)
        verbose_name = 'Задача'
        verbose_name_plural = 'Задачи'
    
    def __str__(self):
        return f'Task: {self.name} - Ending date: {self.end_date}'
    
    def get_absolute_url(self):
        return reverse("###", args=[self.slug,])
    
