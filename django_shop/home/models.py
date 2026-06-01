from django.db import models

# Create your models here.
class Departments(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField()

def __str__(self):
    return self.name

class Doctors(models.Model):
    doc_name=models.CharField(max_length=225)
    spec=models.CharField(max_length=225)
    name=models.ForeignKey(Departments,on_delete=models.CASCADE)
    doc_image=models.ImageField(upload_to='doctors')

