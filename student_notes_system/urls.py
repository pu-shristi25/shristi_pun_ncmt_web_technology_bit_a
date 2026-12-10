
from django.urls import path
from notes import views

urlpatterns = [
    path("", views.home, name="home"),
    path("upload/", views.upload_note, name="upload_note"),
    path("download/<int:note_id>/", views.download_note, name="download_note"),
]
