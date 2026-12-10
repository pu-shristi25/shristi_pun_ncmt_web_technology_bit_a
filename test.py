
from django.test import TestCase
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse

from .models import Note
from .forms import NoteUploadForm


class NoteModelTest(TestCase):

    def setUp(self):
        self.note = Note.objects.create(
            title="Python Basics",
            subject="Computer Science",
            class_level="BIT 2nd Year",
            chapter="Introduction to Python",
        )

    def test_note_creation(self):
        self.assertEqual(self.note.title, "Python Basics")

    def test_note_subject(self):
        self.assertEqual(
            self.note.subject,
            "Computer Science"
        )


class NoteFormTest(TestCase):

    def test_valid_note_form(self):
        pdf_file = SimpleUploadedFile(
            "python_notes.pdf",
            b"Sample PDF content",
            content_type="application/pdf"
        )

        form_data = {
            "title": "Python Notes",
            "subject": "Computer Science",
            "class_level": "BIT 2nd Year",
            "chapter": "Python Basics",
        }

        form = NoteUploadForm(
            data=form_data,
            files={"file": pdf_file}
        )

        self.assertTrue(form.is_valid(), form.errors)

    def test_invalid_file_upload(self):
        text_file = SimpleUploadedFile(
            "notes.txt",
            b"Sample text",
            content_type="text/plain"
        )

        form_data = {
            "title": "Test Notes",
            "subject": "Computer Science",
            "class_level": "BIT 2nd Year",
            "chapter": "Introduction",
        }

        form = NoteUploadForm(
            data=form_data,
            files={"file": text_file}
        )

        self.assertFalse(form.is_valid())


class NoteViewTest(TestCase):

    def test_home_page(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
