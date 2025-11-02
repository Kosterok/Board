from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from board.models import Ad, Category
from board.emails import send_templated_mail
from django.conf import settings

class Command(BaseCommand):
    help = 'Отправляет еженедельный дайджест подписчикам категорий'

    def handle(self, *args, **options):
        since = timezone.now() - timedelta(days=7)
        for category in Category.objects.all():
            ads = Ad.objects.filter(category=category, created_at__gte=since)
            if not ads.exists():
                continue
            for user in category.subscribers.all():
                if not user.email:
                    continue
                ctx = {"ads": ads, "site": settings.SITE_URL}
                send_templated_mail(
                    subject=f'Дайджест по категории {category.name}',
                    to_email=user.email,
                    txt_template='emails/weekly_digest.txt',
                    context=ctx,
                )
        self.stdout.write(self.style.SUCCESS('Weekly digest sent'))