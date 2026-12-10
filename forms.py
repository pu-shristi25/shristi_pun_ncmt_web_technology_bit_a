
from django import forms
from .models import Note


class NoteUploadForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = [
            "title",
            "subject",
            "class_level",
            "chapter",
            "description",
            "file",
        ]

    def clean_file(self):
        uploaded_file = self.cleaned_data.get("file")

        if uploaded_file:
            if not uploaded_file.name.lower().endswith(".pdf"):
                raise forms.ValidationError("Only PDF files are allowed.")

            if uploaded_file.size > 10 * 1024 * 1024:
                raise forms.ValidationError(
                    "File size must not exceed 10 MB."
                )

        return uploaded_file
