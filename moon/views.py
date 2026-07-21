from django.shortcuts import render
from .models import MoonObject


def moon_detail(request,id):
    moon_object = MoonObject.objects.get(id=id)

    return render(
        request,
        "moon/detail.html",
    {
        "moon_object":moon_object
    }
    )


# Create your views here.
