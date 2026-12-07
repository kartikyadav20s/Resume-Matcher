from django.shortcuts import render
from .forms import MatchForm
from .nlp import extract_text_from_pdf, analyse


def home(request):
    context = {}
    if request.method == "POST":
        form = MatchForm(request.POST, request.FILES)
        if form.is_valid():
            resume_text = extract_text_from_pdf(form.cleaned_data["resume"])
            if not resume_text.strip():
                form.add_error("resume", "Could not read text from this PDF (maybe it's a scanned image).")
            else:
                context["result"] = analyse(resume_text, form.cleaned_data["job_description"])
    else:
        form = MatchForm()
    context["form"] = form
    return render(request, "matcher/home.html", context)