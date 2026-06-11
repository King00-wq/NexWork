from django.core.management.base import BaseCommand
from apps.profiles.models import Skill

SKILLS = [
    ("Python", "Backend"), ("Django", "Backend"), ("FastAPI", "Backend"),
    ("JavaScript", "Frontend"), ("TypeScript", "Frontend"), ("React", "Frontend"),
    ("Next.js", "Frontend"), ("Vue.js", "Frontend"), ("TailwindCSS", "Frontend"),
    ("Node.js", "Backend"), ("PostgreSQL", "Database"), ("MongoDB", "Database"),
    ("Redis", "Database"), ("Docker", "DevOps"), ("AWS", "DevOps"),
    ("Machine Learning", "AI/ML"), ("PyTorch", "AI/ML"), ("TensorFlow", "AI/ML"),
    ("LangChain", "AI/ML"), ("Figma", "Design"), ("UI/UX Design", "Design"),
    ("GraphQL", "Backend"), ("REST APIs", "Backend"), ("Git", "Tools"),
    ("Linux", "Tools"), ("Kubernetes", "DevOps"), ("CI/CD", "DevOps"),
]


class Command(BaseCommand):
    help = "Seed the database with common skills"

    def handle(self, *args, **kwargs):
        created = 0
        for name, category in SKILLS:
            _, was_created = Skill.objects.get_or_create(name=name, defaults={"category": category})
            if was_created:
                created += 1
        self.stdout.write(self.style.SUCCESS(f"Seeded {created} new skills ({len(SKILLS)} total)."))
