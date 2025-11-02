from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings


def send_templated_mail(subject, to_email, txt_template, html_template=None, context=None):
    context = context or {}
    text_body = render_to_string(txt_template, context)
    email = EmailMultiAlternatives(subject, text_body, settings.DEFAULT_FROM_EMAIL, [to_email])
    if html_template:
        html_body = render_to_string(html_template, context)
        email.attach_alternative(html_body, 'text/html')
    email.send(fail_silently=False)