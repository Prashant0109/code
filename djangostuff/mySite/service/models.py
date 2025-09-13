from django.db import models

# Create your models here.
#python manage.py startapp <Model Name :service>
#python manage.py makemigrations
#python manage.py migrate

class Service(models.Model):
    service_title = models.CharField(max_length=50)
    service_image = models.CharField(max_length=50)
    service_description = models.TextField()
    service_type = models.CharField(max_length=50,default="")
    service_amount = models.FloatField(max_length=11,default=0)
    service_bedroom = models.FloatField(max_length=11,default=0)
    service_bathroom = models.FloatField(max_length=11,default=0)
    service_area = models.FloatField(max_length=11,default=0)
    service_floor = models.FloatField(max_length=11,default=0)
    service_parking = models.TextField(max_length=11,default=0)
    #createdAt = models.TimeField()