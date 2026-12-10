
from django.shortcuts import render, redirect
from django.db.models import Q
from .models import Note


def home(request):
    query = request.GET.get("q", "").strip()

    notes = Note.objects.all().order_by("-uploaded_at")

    if query:
        notes = notes.filter(
            Q(title__icontains=query)
            | Q(subject__icontains=query)
            | Q(class_level__icontains=query)
            | Q(chapter__icontains=query)
        )

    return render(
        request,
        "notes/home.html",
        {"notes": notes, "query": query},
    )


def upload_note(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        subject = request.POST.get("subject", "").strip()
        class_level = request.POST.get("class_level", "").strip()
        chapter = request.POST.get("chapter", "").strip()
        description = request.POST.get("description", "").strip()
        uploaded_file = request.FILES.get("file")

        if not all([title, subject, class_level, chapter, uploaded_file]):
            return render(
                request,
                "notes/upload.html",
                {"error": "Please complete all required fields."},
            )

        if not uploaded_file.name.lower().endswith(".pdf"):
            return render(
                request,
                "notes/upload.html",
                {"error": "Please upload a PDF file."},
            )

        if uploaded_file.size > 10 * 1024 * 1024:
            return render(
                request,
                "notes/upload.html",
                {"error": "File size must be 10 MB or less."},
            )

        Note.objects.create(
            title=title,
            subject=subject,
            class_level=class_level,
            chapter=chapter,
            description=description,
            file=uploaded_file,
        )

        return redirect("home")

    return render(request, "notes/upload.html")
