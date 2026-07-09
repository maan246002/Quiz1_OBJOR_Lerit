from django.db import models

# Create your models here.
class Project(models.Model):
    project_name = models.TextField(max_length=100)
    description = models.TextField(max_length=250)
    tech_stack = models.TextField
    link = models.TextField

    def __str__(self):
        return str(self.project_name)
    
class Personal_Information(models.Model):
    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=2)
    last_name = models.CharField(max_length=100)
    summary = models.TextField
    contact_number = models.IntegerField
    email = models.EmailField
    address = models.TextField