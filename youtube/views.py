from django.shortcuts import render
from .models import Video

def index(request):
    videos = Video.objects.all().order_by('-id')
    return render(request, 'youtube/home.html', {'videos': videos})