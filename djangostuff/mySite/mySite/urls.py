"""mySite URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from mySite import views

urlpatterns = [
    
    path('admin/', admin.site.urls),
    path('aboutus/',views.aboutus, name="aboutus"),
    path('contactus/',views.contactus,name="contactus"),
    path('frmSubmit/',views.form_submit,name="frmSubmit"),
    path('submitForm/',views.submitForm,name="submitForm"),
    path('property/',views.property,name="property"),
    path('property-details/',views.property_details,name="property-details"),
    path('course/',views.course),
    path('calculator/',views.calculator,name="calculator"),
    path('marksheet/',views.marksheet,name="marksheet"),
    path('evenOdd/',views.evenOdd,name="evenOdd"),
    path('',views.home,name="home"),
    path('course/<int:courseid>',views.courseDetail),
    path('course/<str:courseid>',views.courseDetailStr),
    path('course/<courseid>',views.courseDetailSlg),
    path('newsdetails/<newsid>',views.newsdetails),
]
