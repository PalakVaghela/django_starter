from django.db import models
from django.utils import timezone

# Create your models here.
class testFirstModel(models.Model):
    STACK_CHOICE = [
        ('full_stack', 'Full stack'),
        ('frontend', 'Frontend'),
        ('backend', 'Backend')
    ]

    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to="charis/")
    date_added = models.DateTimeField(default=timezone.now)
    type = models.CharField(max_length=20, choices=STACK_CHOICE)
    # it is like selection field in odoo

    def __str__(self):
        return self.name
