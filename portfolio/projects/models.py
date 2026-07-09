from django.db import models

# Create your models here.
class Project(models.Model):
    project_name = models.TextField(max_length=100)
    description = models.TextField(max_length=250)
    tech_stack = models.TextField
    link = models.TextField

    def __str__(self):
        return str(self.project_name)
    
class Info(models.Model):
    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=2)
    last_name = models.CharField(max_length=100)
    summary = models.TextField(max_length=100)
    contact_number = models.IntegerField
    email = models.EmailField(max_length=100)
    address = models.TextField(max_length=100)
