from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.core.validators import MinLengthValidator
import uuid


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)
    subscribers = models.ManyToManyField(User, blank=True, related_name='category_subscriptions')


    def __str__(self):
        return self.name


class Ad(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ads')
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='ads')
    title = models.CharField(max_length=200)
    content = models.TextField(validators=[MinLengthValidator(20)])
    created_at = models.DateTimeField(auto_now_add=True)


class Meta:
    ordering = ['-created_at']

    def __str__(self):
        return self.title


class Response(models.Model):
    ad = models.ForeignKey(Ad, on_delete=models.CASCADE, related_name='responses')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='responses')
    text = models.TextField(validators=[MinLengthValidator(5)])
    created_at = models.DateTimeField(auto_now_add=True)
    is_accepted = models.BooleanField(default=False)


class Meta:
    ordering = ['-created_at']
    unique_together = ('ad', 'author', 'text')

    def __str__(self):
        return f"Отклик {self.author} на '{self.ad}'"


class EmailVerification(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='email_verification')
    code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()


    @classmethod
    def create_for_user(cls, user):
        code = str(uuid.uuid4().int)[0:6]
        return cls.objects.create(user=user, code=code, expires_at=timezone.now() + timezone.timedelta(minutes=30))


    def is_valid(self):
        return timezone.now() <= self.expires_at