from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def vijji(request):
    return render(request,'silpa.html')
