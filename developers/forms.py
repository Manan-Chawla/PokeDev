from django import forms

from .models import DeveloperProfile, Project


class DeveloperProfileForm(forms.ModelForm):
    class Meta:
        model = DeveloperProfile
        fields = [
            "gender",
            "phone",
            "bio",
            "location",
            "college",
            "degree",
            "current_company",
            "experience_years",
            "tech_stack",
            "skills",
            "languages",
            "interests",
            "portfolio_url",
            "linkedin_url",
            "github_url",
            "twitter_url",
            "leetcode_url",
            "hackerrank_url",
            "resume",
            "github_stars",
            "github_followers",
            "github_repositories",
            "certifications",
        ]
        widgets = {
            "bio": forms.Textarea(attrs={"rows": 4}),
            "skills": forms.CheckboxSelectMultiple(),
        }

    def save(self, commit=True):
        profile = super().save(commit=False)
        profile.avatar_style = "pixel-sun" if profile.gender == "female" else "pixel-orbit"
        if commit:
            profile.save()
            self.save_m2m()
        return profile


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = [
            "title",
            "description",
            "technologies_used",
            "github_link",
            "live_demo",
            "image",
            "tags",
            "category",
            "start_date",
            "end_date",
            "status",
        ]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
            "start_date": forms.DateInput(attrs={"type": "date"}),
            "end_date": forms.DateInput(attrs={"type": "date"}),
        }
