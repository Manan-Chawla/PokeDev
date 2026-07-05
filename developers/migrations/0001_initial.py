# Generated for PokeDev initial schema.
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="Badge",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120, unique=True)),
                ("description", models.CharField(max_length=240)),
                ("icon", models.CharField(default="fa-solid fa-bolt", max_length=60)),
                ("accent", models.CharField(default="#facc15", max_length=20)),
            ],
            options={"ordering": ["name"]},
        ),
        migrations.CreateModel(
            name="Skill",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=80, unique=True)),
                ("color", models.CharField(default="#2563eb", max_length=20)),
            ],
            options={"ordering": ["name"]},
        ),
        migrations.CreateModel(
            name="DeveloperProfile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("gender", models.CharField(choices=[("male", "Male"), ("female", "Female")], default="male", max_length=12)),
                ("avatar_style", models.CharField(choices=[("pixel-orbit", "Pixel Orbit"), ("pixel-sun", "Pixel Sun")], default="pixel-orbit", max_length=30)),
                ("phone", models.CharField(blank=True, max_length=30)),
                ("bio", models.TextField(blank=True)),
                ("location", models.CharField(blank=True, db_index=True, max_length=120)),
                ("college", models.CharField(blank=True, db_index=True, max_length=160)),
                ("degree", models.CharField(blank=True, max_length=160)),
                ("current_company", models.CharField(blank=True, db_index=True, max_length=160)),
                ("experience_years", models.DecimalField(decimal_places=1, default=0, max_digits=4)),
                ("tech_stack", models.CharField(blank=True, max_length=280)),
                ("languages", models.CharField(blank=True, max_length=220)),
                ("interests", models.CharField(blank=True, max_length=220)),
                ("portfolio_url", models.URLField(blank=True)),
                ("linkedin_url", models.URLField(blank=True)),
                ("github_url", models.URLField(blank=True)),
                ("twitter_url", models.URLField(blank=True)),
                ("leetcode_url", models.URLField(blank=True)),
                ("hackerrank_url", models.URLField(blank=True)),
                ("resume", models.FileField(blank=True, null=True, upload_to="resumes/")),
                ("github_stars", models.PositiveIntegerField(default=0)),
                ("github_followers", models.PositiveIntegerField(default=0)),
                ("github_repositories", models.PositiveIntegerField(default=0)),
                ("certifications", models.PositiveIntegerField(default=0)),
                ("terms_accepted", models.BooleanField(default=False)),
                ("is_suspended", models.BooleanField(default=False)),
                ("is_approved", models.BooleanField(default=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("badges", models.ManyToManyField(blank=True, related_name="developers", to="developers.badge")),
                ("skills", models.ManyToManyField(blank=True, related_name="developers", to="developers.skill")),
                ("user", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name="developer_profile", to=settings.AUTH_USER_MODEL)),
            ],
            options={"ordering": ["user_id"]},
        ),
        migrations.CreateModel(
            name="Activity",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("message", models.CharField(max_length=220)),
                ("icon", models.CharField(default="fa-solid fa-sparkles", max_length=60)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("profile", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="activities", to="developers.developerprofile")),
            ],
            options={"verbose_name_plural": "Activities", "ordering": ["-created_at"]},
        ),
        migrations.CreateModel(
            name="Project",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=160)),
                ("description", models.TextField()),
                ("technologies_used", models.CharField(max_length=280)),
                ("github_link", models.URLField(blank=True)),
                ("live_demo", models.URLField(blank=True)),
                ("image", models.ImageField(blank=True, null=True, upload_to="project_images/")),
                ("tags", models.CharField(blank=True, max_length=220)),
                ("category", models.CharField(choices=[("web", "Web App"), ("mobile", "Mobile"), ("ai", "AI / ML"), ("backend", "Backend"), ("open-source", "Open Source"), ("other", "Other")], default="web", max_length=30)),
                ("start_date", models.DateField(blank=True, null=True)),
                ("end_date", models.DateField(blank=True, null=True)),
                ("status", models.CharField(choices=[("concept", "Concept"), ("building", "Building"), ("launched", "Launched"), ("archived", "Archived")], default="building", max_length=30)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("owner", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="projects", to="developers.developerprofile")),
            ],
            options={"ordering": ["-updated_at"]},
        ),
        migrations.AddIndex(model_name="developerprofile", index=models.Index(fields=["location", "current_company"], name="dev_profile_loc_company_idx")),
        migrations.AddIndex(model_name="developerprofile", index=models.Index(fields=["college"], name="dev_profile_college_idx")),
        migrations.AddIndex(model_name="project", index=models.Index(fields=["title", "category", "status"], name="project_title_cat_status_idx")),
    ]
