
from functools import wraps
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect


def student_required(view_func):

    @wraps(view_func)
    @login_required(login_url="login")
    def wrapper(request, *args, **kwargs):

        # Check whether the user is authenticated
        if not request.user.is_authenticated:
            return redirect("login")

        # Allow access to the view
        return view_func(request, *args, **kwargs)

    return wrapper
