from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from .models import Response, Ad
from .emails import send_templated_mail

@receiver(post_save, sender=Response)
def notify_author_on_response(sender, instance: Response, created, **kwargs):
    if not created:
        return
    ad = instance.ad
    subject = f"Новый отклик на ваше объявление: {ad.title}"
    ctx = {"ad": ad, "response": instance, "site": settings.SITE_URL}
    send_templated_mail(subject, ad.author.email, 'emails/response_created.txt', context=ctx)

@receiver(post_save, sender=Ad)
def notify_subscribers_on_new_ad(sender, instance: Ad, created, **kwargs):
    if not created:
        return
    category = instance.category
    subject = f"Новое объявление в категории: {category.name}"
    for user in category.subscribers.all():
        if user.email:
            ctx = {"ad": instance, "category": category, "site": settings.SITE_URL}
            send_templated_mail(subject, user.email, 'emails/new_ad_for_category.txt', context=ctx)