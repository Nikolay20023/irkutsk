from django.http import HttpResponse
from django.shortcuts import render
from django.template import loader
from .models import Slider, Slide


def index(request):

    template = "polls/index.html"

    slider = Slider.objects.first()
    slides = slider.slides.all() if slider else []

    return render(request, template, {
        "slider": slider,
        "slides": slides
    })