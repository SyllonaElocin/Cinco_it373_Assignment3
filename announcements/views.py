from django.shortcuts import render, get_object_or_404
from .models import Announcement

# Create your views here.
def home(request):
    return render(request, "home.html")

def announcements_list(request):
    announcements = Announcement.objects.all().order_by('created')
    return render(request, "announcements/list.html", {"announcements": announcements})

def announcement_detail(request, id):
    announcement = get_object_or_404(Announcement, id=id)
    return render(request, "announcements/detail.html", {"announcement": announcement})