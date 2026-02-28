from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def silpa(request):
    return render(request,'vankayala.html')
