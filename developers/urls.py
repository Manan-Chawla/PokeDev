from django.urls import path

from .views import (
    DashboardView,
    DeveloperDetailView,
    DeveloperSearchView,
    ProfileUpdateView,
    ProjectCreateView,
    ProjectDeleteView,
    ProjectListView,
    ProjectUpdateView,
)

app_name = "developers"

urlpatterns = [
    path("dashboard/", DashboardView.as_view(), name="dashboard"),
    path("profile/edit/", ProfileUpdateView.as_view(), name="profile_edit"),
    path("projects/", ProjectListView.as_view(), name="projects"),
    path("projects/new/", ProjectCreateView.as_view(), name="project_create"),
    path("projects/<int:pk>/edit/", ProjectUpdateView.as_view(), name="project_update"),
    path("projects/<int:pk>/delete/", ProjectDeleteView.as_view(), name="project_delete"),
    path("search/", DeveloperSearchView.as_view(), name="search"),
    path("@<slug:username>/", DeveloperDetailView.as_view(), name="profile_detail"),
]
