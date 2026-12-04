from django.core.management.base import BaseCommand
from django.utils import timezone

from blog.models import Post


class Command(BaseCommand):
    help = 'Automatically publish articles whose scheduled time has arrived.'

    def handle(self, *args, **options):
        current_time = timezone.now()

        updated_count = Post.objects.filter(
            status='draft',
            scheduled_at__isnull=False,
            scheduled_at__lte=current_time,
        ).update(
            status='published',
            published_at=current_time,
        )

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully published {updated_count} scheduled article(s).'
            )
        )
