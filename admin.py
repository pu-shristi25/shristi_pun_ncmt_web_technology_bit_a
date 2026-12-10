
from django.contrib import admin
from .models import Note


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "subject",
        "class_level",
        "chapter",
        "uploaded_at",
    )
    search_fields = ("title", "subject", "chapter")
    list_filter = ("subject", "class_level")
