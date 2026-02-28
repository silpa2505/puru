from django.urls import path
from app1.views import *
app_name='anywhere'
urlpatterns=[
    path('vijji/',vijji,name='vijji'),
]