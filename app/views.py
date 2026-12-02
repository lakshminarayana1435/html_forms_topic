from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
from app.models import *

def insertTopic(request):
    tn=input("Enter topic name :")
    TTO=Topic.objects.get_or_create(topic_name=tn)
    if TTO[1]:
        QSLTO=Topic.objects.all()
        d={'QSLTO':QSLTO}
        return render(request,'display_topic.html',d)
    else:
        return HttpResponse(f'{tn} is already present .')

def display_topic(request):
    QSLTO=Topic.objects.all()


    d={'QSLTO':QSLTO}
    return render(request,'display_topic.html',d)
