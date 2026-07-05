from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView

from .forms import DeveloperProfileForm, ProjectForm
from .mixins import TermsRequiredMixin
from .models import Activity, DeveloperProfile, Project


class LandingView(TemplateView):
    template_name = "developers/landing.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["featured_profiles"] = DeveloperProfile.objects.filter(is_approved=True, is_suspended=False).select_related("user").prefetch_related("skills", "badges")[:3]
        return context


class DashboardView(LoginRequiredMixin, TermsRequiredMixin, TemplateView):
    template_name = "developers/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        profile = self.request.user.developer_profile
        context.update(
            {
                "profile": profile,
                "projects": profile.projects.all()[:4],
                "activities": profile.activities.all()[:5],
                "notifications": [
                    "Recruiter mode profile card is live.",
                    "Add three project tags to improve search ranking.",
                    "Refresh GitHub stats after your next launch.",
                ],
            }
        )
        return context


class ProfileUpdateView(LoginRequiredMixin, TermsRequiredMixin, SuccessMessageMixin, UpdateView):
    form_class = DeveloperProfileForm
    template_name = "developers/profile_form.html"
    success_url = reverse_lazy("developers:dashboard")
    success_message = "Profile upgraded. Your card is sharper now."

    def get_object(self):
        return self.request.user.developer_profile


class ProjectListView(LoginRequiredMixin, TermsRequiredMixin, ListView):
    template_name = "developers/project_list.html"
    context_object_name = "projects"

    def get_queryset(self):
        return self.request.user.developer_profile.projects.all()


class ProjectCreateView(LoginRequiredMixin, TermsRequiredMixin, SuccessMessageMixin, CreateView):
    model = Project
    form_class = ProjectForm
    template_name = "developers/project_form.html"
    success_url = reverse_lazy("developers:projects")
    success_message = "Project added to your collection."

    def form_valid(self, form):
        form.instance.owner = self.request.user.developer_profile
        response = super().form_valid(form)
        Activity.objects.create(profile=form.instance.owner, message=f"Added project card: {form.instance.title}", icon="fa-solid fa-layer-group")
        return response


class ProjectUpdateView(LoginRequiredMixin, TermsRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Project
    form_class = ProjectForm
    template_name = "developers/project_form.html"
    success_url = reverse_lazy("developers:projects")
    success_message = "Project card updated."

    def get_queryset(self):
        return self.request.user.developer_profile.projects.all()


class ProjectDeleteView(LoginRequiredMixin, TermsRequiredMixin, SuccessMessageMixin, DeleteView):
    model = Project
    template_name = "developers/project_confirm_delete.html"
    success_url = reverse_lazy("developers:projects")
    success_message = "Project removed."

    def get_queryset(self):
        return self.request.user.developer_profile.projects.all()


class DeveloperSearchView(LoginRequiredMixin, TermsRequiredMixin, ListView):
    model = DeveloperProfile
    template_name = "developers/search.html"
    context_object_name = "profiles"
    paginate_by = 12

    def get_queryset(self):
        queryset = DeveloperProfile.objects.filter(is_approved=True, is_suspended=False).select_related("user").prefetch_related("skills", "badges")
        query = self.request.GET.get("q", "").strip()
        if query:
            queryset = queryset.filter(
                Q(user__first_name__icontains=query)
                | Q(user__last_name__icontains=query)
                | Q(user__username__icontains=query)
                | Q(skills__name__icontains=query)
                | Q(tech_stack__icontains=query)
                | Q(college__icontains=query)
                | Q(current_company__icontains=query)
                | Q(location__icontains=query)
                | Q(languages__icontains=query)
            ).distinct()
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["query"] = self.request.GET.get("q", "")
        return context


class DeveloperDetailView(LoginRequiredMixin, TermsRequiredMixin, DetailView):
    model = DeveloperProfile
    template_name = "developers/profile_detail.html"
    context_object_name = "profile"
    slug_field = "user__username"
    slug_url_kwarg = "username"

    def get_queryset(self):
        return DeveloperProfile.objects.filter(is_approved=True, is_suspended=False).select_related("user").prefetch_related("skills", "badges", "projects")
