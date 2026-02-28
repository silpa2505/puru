from django.urls import path
from app.views import *
app_name='something'
urlpatterns=[
    path('silpa/',silpa,name='silpa'),
]