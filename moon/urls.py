from django.urls import path
from . import views


urlpatterns = [

    path(
        "object/<int:id>/",
        views.moon_detail
    ),
    path(
        "",
        views.moon_list
    ),


]