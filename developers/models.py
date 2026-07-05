from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse


class Skill(models.Model):
    name = models.CharField(max_length=80, unique=True)
    color = models.CharField(max_length=20, default="#2563eb")

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Badge(models.Model):
    name = models.CharField(max_length=120, unique=True)
    description = models.CharField(max_length=240)
    icon = models.CharField(max_length=60, default="fa-solid fa-bolt")
    accent = models.CharField(max_length=20, default="#facc15")

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class DeveloperProfile(models.Model):
    GENDER_CHOICES = (("male", "Male"), ("female", "Female"))
    AVATAR_CHOICES = (("pixel-orbit", "Pixel Orbit"), ("pixel-sun", "Pixel Sun"))

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="developer_profile")
    gender = models.CharField(max_length=12, choices=GENDER_CHOICES, default="male")
    avatar_style = models.CharField(max_length=30, choices=AVATAR_CHOICES, default="pixel-orbit")
    phone = models.CharField(max_length=30, blank=True)
    bio = models.TextField(blank=True)
    location = models.CharField(max_length=120, blank=True, db_index=True)
    college = models.CharField(max_length=160, blank=True, db_index=True)
    degree = models.CharField(max_length=160, blank=True)
    current_company = models.CharField(max_length=160, blank=True, db_index=True)
    experience_years = models.DecimalField(max_digits=4, decimal_places=1, default=0)
    tech_stack = models.CharField(max_length=280, blank=True)
    languages = models.CharField(max_length=220, blank=True)
    interests = models.CharField(max_length=220, blank=True)
    portfolio_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    leetcode_url = models.URLField(blank=True)
    hackerrank_url = models.URLField(blank=True)
    resume = models.FileField(upload_to="resumes/", blank=True, null=True)
    skills = models.ManyToManyField(Skill, blank=True, related_name="developers")
    badges = models.ManyToManyField(Badge, blank=True, related_name="developers")
    github_stars = models.PositiveIntegerField(default=0)
    github_followers = models.PositiveIntegerField(default=0)
    github_repositories = models.PositiveIntegerField(default=0)
    certifications = models.PositiveIntegerField(default=0)
    terms_accepted = models.BooleanField(default=False)
    is_suspended = models.BooleanField(default=False)
    is_approved = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["user_id"]
        indexes = [
            models.Index(fields=["location", "current_company"], name="dev_profile_loc_company_idx"),
            models.Index(fields=["college"], name="dev_profile_college_idx"),
        ]

    def __str__(self):
        return self.display_name

    @property
    def display_name(self):
        full_name = self.user.get_full_name().strip()
        return full_name or self.user.username

    @property
    def developer_level(self):
        total = sum(item["points"] for item in self.level_breakdown)
        return max(1, min(99, total))

    @property
    def level_breakdown(self):
        star_points = min(self.github_stars // 5, 18)
        follower_points = min(self.github_followers // 10, 14)
        return [
            {"label": "Base profile", "points": 5, "help": "Every accepted PokeDev profile starts here."},
            {"label": "Projects", "points": self.projects.count() * 6, "help": "+6 for each project card you publish."},
            {"label": "Skills", "points": self.skills.count() * 2, "help": "+2 for each selected skill."},
            {"label": "GitHub stars", "points": star_points, "help": "+1 per 5 stars, capped at 18."},
            {"label": "GitHub followers", "points": follower_points, "help": "+1 per 10 followers, capped at 14."},
            {"label": "Experience", "points": int(float(self.experience_years) * 4), "help": "+4 per year of experience."},
            {"label": "Certifications", "points": self.certifications * 4, "help": "+4 for each certification."},
        ]

    @property
    def level_guidance(self):
        return [
            "Level increases when you add projects, skills, GitHub stars, GitHub followers, experience years, or certifications.",
            "Level decreases if you remove projects or skills, lower GitHub stats, reduce experience, or remove certifications.",
            "The final level is clamped between 1 and 99 so profiles stay comparable.",
        ]

    @property
    def level_title(self):
        level = self.developer_level
        if level >= 50:
            return "Full Stack Master"
        if level >= 35:
            return "AI Engineer"
        if level >= 20:
            return "Backend Explorer"
        return "Junior Developer"

    @property
    def completion_percentage(self):
        fields = [
            self.bio,
            self.location,
            self.college,
            self.degree,
            self.current_company,
            self.tech_stack,
            self.portfolio_url,
            self.linkedin_url,
            self.github_url,
            self.resume,
        ]
        filled = sum(1 for value in fields if value)
        if self.skills.exists():
            filled += 1
        if self.projects.exists():
            filled += 1
        return int((filled / 12) * 100)

    def get_absolute_url(self):
        return reverse("developers:profile_detail", kwargs={"username": self.user.username})


class Project(models.Model):
    STATUS_CHOICES = (
        ("concept", "Concept"),
        ("building", "Building"),
        ("launched", "Launched"),
        ("archived", "Archived"),
    )
    CATEGORY_CHOICES = (
        ("web", "Web App"),
        ("mobile", "Mobile"),
        ("ai", "AI / ML"),
        ("backend", "Backend"),
        ("open-source", "Open Source"),
        ("other", "Other"),
    )

    owner = models.ForeignKey(DeveloperProfile, on_delete=models.CASCADE, related_name="projects")
    title = models.CharField(max_length=160)
    description = models.TextField()
    technologies_used = models.CharField(max_length=280)
    github_link = models.URLField(blank=True)
    live_demo = models.URLField(blank=True)
    image = models.ImageField(upload_to="project_images/", blank=True, null=True)
    tags = models.CharField(max_length=220, blank=True)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default="web")
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="building")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]
        indexes = [models.Index(fields=["title", "category", "status"], name="project_title_cat_status_idx")]

    def __str__(self):
        return self.title


class Activity(models.Model):
    profile = models.ForeignKey(DeveloperProfile, on_delete=models.CASCADE, related_name="activities")
    message = models.CharField(max_length=220)
    icon = models.CharField(max_length=60, default="fa-solid fa-sparkles")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "Activities"

    def __str__(self):
        return self.message
