
from django.core.exceptions import ValidationError
from pathlib import Path


def validate_note_file(uploaded_file):

    # Check file extension
    allowed_extensions = [".pdf"]

    file_extension = Path(uploaded_file.name).suffix.lower()

    if file_extension not in allowed_extensions:
        raise ValidationError(
            "Only PDF files are allowed."
        )

    # Check file size (maximum 10 MB)
    max_size = 10 * 1024 * 1024

    if uploaded_file.size > max_size:
        raise ValidationError(
            "File size must not exceed 10 MB."
        )

    return uploaded_file
