from django.urls import path
from . import views
from .api import events

urlpatterns = [

    path(
        '',
        views.calendar,
        name='calendar'
    ),

]