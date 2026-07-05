from django.contrib import admin

from .models import Activity, Badge, DeveloperProfile, Project, Skill


@admin.register(DeveloperProfile)
class DeveloperProfileAdmin(admin.ModelAdmin):
    list_display = ("display_name", "location", "current_company", "developer_level", "terms_accepted", "is_approved", "is_suspended")
    list_filter = ("terms_accepted", "is_approved", "is_suspended", "gender")
    search_fields = ("user__username", "user__first_name", "user__last_name", "location", "college", "current_company")
    filter_horizontal = ("skills", "badges")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "category", "status", "updated_at")
    list_filter = ("category", "status")
    search_fields = ("title", "description", "technologies_used", "owner__user__username")


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    search_fields = ("name",)


@admin.register(Badge)
class BadgeAdmin(admin.ModelAdmin):
    search_fields = ("name", "description")


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ("profile", "message", "created_at")
    search_fields = ("message", "profile__user__username")
