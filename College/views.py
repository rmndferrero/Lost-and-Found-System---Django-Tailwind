from django.shortcuts import render

def index(request):
    return render(request, 'College/index.html')
