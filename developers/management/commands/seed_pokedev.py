from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from developers.models import Activity, Badge, Project, Skill


class Command(BaseCommand):
    help = "Seed PokeDev with launch-ready sample data."

    def handle(self, *args, **options):
        skills = {
            "Python": "#2563eb",
            "Django": "#0b0f19",
            "React": "#38bdf8",
            "AI": "#facc15",
            "PostgreSQL": "#2563eb",
            "AWS": "#f59e0b",
            "TypeScript": "#2563eb",
            "Docker": "#0ea5e9",
        }
        skill_objects = {name: Skill.objects.get_or_create(name=name, defaults={"color": color})[0] for name, color in skills.items()}

        badge_specs = [
            ("Python Master", "Ships robust Python systems.", "fa-brands fa-python", "#2563eb"),
            ("AI Builder", "Turns models into useful products.", "fa-solid fa-brain", "#facc15"),
            ("Cloud Explorer", "Deploys with confidence.", "fa-solid fa-cloud", "#38bdf8"),
            ("Open Source Contributor", "Builds in public.", "fa-solid fa-code-branch", "#0b0f19"),
        ]
        badges = [Badge.objects.get_or_create(name=name, defaults={"description": desc, "icon": icon, "accent": accent})[0] for name, desc, icon, accent in badge_specs]

        samples = [
            {
                "username": "ada-builds",
                "first_name": "Ada",
                "last_name": "Verma",
                "email": "ada@example.com",
                "gender": "female",
                "location": "Bengaluru",
                "company": "NovaGrid",
                "college": "IIT Bombay",
                "bio": "Full stack engineer building AI-enabled SaaS systems with careful product taste.",
                "stack": "Python, Django, React, PostgreSQL, AI",
                "skills": ["Python", "Django", "React", "AI"],
                "stars": 184,
                "followers": 92,
                "repos": 38,
            },
            {
                "username": "kai-systems",
                "first_name": "Kai",
                "last_name": "Menon",
                "email": "kai@example.com",
                "gender": "male",
                "location": "Pune",
                "company": "Cloudlane",
                "college": "BITS Pilani",
                "bio": "Backend explorer focused on distributed systems, APIs, and reliable deployments.",
                "stack": "Django, PostgreSQL, AWS, Docker",
                "skills": ["Python", "Django", "PostgreSQL", "AWS", "Docker"],
                "stars": 96,
                "followers": 61,
                "repos": 27,
            },
            {
                "username": "mira-ui",
                "first_name": "Mira",
                "last_name": "Shah",
                "email": "mira@example.com",
                "gender": "female",
                "location": "Mumbai",
                "company": "FramerWorks",
                "college": "VJTI",
                "bio": "Frontend artist who loves animation systems, clean interfaces, and measurable UX.",
                "stack": "React, TypeScript, AI, Docker",
                "skills": ["React", "TypeScript", "AI", "Docker"],
                "stars": 142,
                "followers": 78,
                "repos": 31,
            },
        ]

        for sample in samples:
            user, created = User.objects.get_or_create(
                username=sample["username"],
                defaults={
                    "first_name": sample["first_name"],
                    "last_name": sample["last_name"],
                    "email": sample["email"],
                },
            )
            if created:
                user.set_password("PokeDev@2026")
                user.save()
            profile = user.developer_profile
            profile.gender = sample["gender"]
            profile.avatar_style = "pixel-sun" if sample["gender"] == "female" else "pixel-orbit"
            profile.location = sample["location"]
            profile.current_company = sample["company"]
            profile.college = sample["college"]
            profile.degree = "Computer Science"
            profile.bio = sample["bio"]
            profile.tech_stack = sample["stack"]
            profile.languages = "Python, JavaScript, SQL"
            profile.interests = "Open source, product design, developer tools"
            profile.portfolio_url = f"https://{sample['username']}.example.com"
            profile.linkedin_url = f"https://linkedin.com/in/{sample['username']}"
            profile.github_url = f"https://github.com/{sample['username']}"
            profile.github_stars = sample["stars"]
            profile.github_followers = sample["followers"]
            profile.github_repositories = sample["repos"]
            profile.certifications = 2
            profile.terms_accepted = True
            profile.save()
            profile.skills.set(skill_objects[name] for name in sample["skills"])
            profile.badges.set(badges[:3])

            Project.objects.get_or_create(
                owner=profile,
                title=f"{sample['first_name']}'s Signal Engine",
                defaults={
                    "description": "A polished portfolio intelligence product with search, scoring, analytics, and recruiter-ready proof surfaces.",
                    "technologies_used": sample["stack"],
                    "github_link": f"https://github.com/{sample['username']}/signal-engine",
                    "live_demo": f"https://demo-{sample['username']}.example.com",
                    "tags": "portfolio, recruiting, analytics",
                    "category": "ai" if "AI" in sample["stack"] else "web",
                    "status": "launched",
                },
            )
            Activity.objects.get_or_create(profile=profile, message="Profile card launched.", defaults={"icon": "fa-solid fa-id-card"})

        self.stdout.write(self.style.SUCCESS("PokeDev seed data is ready. Sample password: PokeDev@2026"))
