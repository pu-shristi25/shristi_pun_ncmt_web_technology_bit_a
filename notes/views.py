
from django.shortcuts import render, redirect, get_object_or_404
from .models import Note
from .forms import NoteUploadForm


def home(request):
    notes = Note.objects.order_by("-uploaded_at")
    return render(request, "notes/home.html", {"notes": notes})


def upload_note(request):
    if request.method == "POST":
        form = NoteUploadForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = NoteUploadForm()

    return render(request, "notes/upload.html", {"form": form})


def download_note(request, note_id):
    note = get_object_or_404(Note, pk=note_id)
    return redirect(note.file.url)
