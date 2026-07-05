from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.views import LoginView as DjangoLoginView
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import FormView, TemplateView

from developers.models import DeveloperProfile

from .forms import RememberMeAuthenticationForm, SignUpForm


class SignUpView(FormView):
    form_class = SignUpForm
    template_name = "accounts/signup.html"
    success_url = reverse_lazy("accounts:terms")

    def form_valid(self, form):
        user = form.save()
        profile = user.developer_profile
        profile.gender = form.cleaned_data["gender"]
        profile.avatar_style = "pixel-sun" if profile.gender == "female" else "pixel-orbit"
        profile.save()
        login(self.request, user)
        return super().form_valid(form)


class LoginView(DjangoLoginView):
    authentication_form = RememberMeAuthenticationForm
    template_name = "accounts/login.html"

    def form_valid(self, form):
        response = super().form_valid(form)
        if not form.cleaned_data.get("remember_me"):
            self.request.session.set_expiry(0)
        return response


class TermsAcceptanceView(TemplateView):
    template_name = "accounts/terms.html"

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("accounts:login")
        if request.user.developer_profile.terms_accepted and request.method == "GET":
            return redirect("developers:dashboard")
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        accepted = request.POST.get("accept_terms") == "on"
        if not accepted:
            messages.error(request, "Please accept the platform rules to continue.")
            return redirect("accounts:terms")
        profile = request.user.developer_profile
        profile.terms_accepted = True
        profile.save(update_fields=["terms_accepted", "updated_at"])
        return redirect("developers:dashboard")
