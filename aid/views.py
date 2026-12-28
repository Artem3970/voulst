from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import HelpRequestForm


def create_request(request):
    form = HelpRequestForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        help_request = form.save(commit=False)
        if request.user.is_authenticated:
            help_request.applicant = request.user
        help_request.save()
        messages.success(request, f"Запит №{help_request.pk} прийнято.")
        return redirect("aid:create")
    return render(request, "aid/create.html", {"form": form})