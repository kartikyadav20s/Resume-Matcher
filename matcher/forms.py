from django import forms


class MatchForm(forms.Form):
    resume = forms.FileField(label="Upload Resume (PDF)")
    job_description = forms.CharField(
        label="Job Description",
        widget=forms.Textarea(attrs={"rows": 10, "placeholder": "Paste the job description here..."}),
    )

    def clean_resume(self):
        f = self.cleaned_data["resume"]
        if not f.name.lower().endswith(".pdf"):
            raise forms.ValidationError("Only PDF files are allowed.")
        if f.size > 5 * 1024 * 1024:
            raise forms.ValidationError("File too large (max 5 MB).")
        return f