from django.core.management.base import BaseCommand

from home.models import HomePage
from home.seed import seed_demo


class Command(BaseCommand):
    help = "Wipe and rebuild the Cargomile demo around today's date."

    def add_arguments(self, parser):
        parser.add_argument(
            "--if-empty", action="store_true",
            help="Only seed when the site has no HomePage yet (used by Docker auto mode).",
        )

    def handle(self, *args, **options):
        if options["if_empty"] and HomePage.objects.exists():
            self.stdout.write("Cargomile demo already present — skipping seed.")
            return
        home = seed_demo()
        self.stdout.write(self.style.SUCCESS(
            f"Demo seeded around {home.last_published_at or 'today'} — admin login: admin / cargomile-demo"
        ))
