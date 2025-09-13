from django.contrib import admin
from django.contrib.admin.sites import site
from service.models import Service

# Register your models here.
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('service_title','service_image','service_description')
    
admin.site.register(Service,ServiceAdmin)