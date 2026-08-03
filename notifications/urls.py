from django.urls import path

from . import views

urlpatterns = [

    path(
        "",
        views.notification_list,
        name="notification_list",
    ),

    path(
        "read/<int:id>/",
        views.mark_notification_read,
        name="notification_read",
    ),

    path(
        "read-all/",
        views.mark_all_read,
        name="notification_read_all",
    ),

]