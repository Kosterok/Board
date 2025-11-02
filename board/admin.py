from django.contrib import admin
from .models import Category, Ad, Response, EmailVerification


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}
    list_display = ('name', 'slug')


@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('title', 'content')


@admin.register(Response)
class ResponseAdmin(admin.ModelAdmin):
    list_display = ('ad', 'author', 'created_at', 'is_accepted')
    list_filter = ('is_accepted', 'created_at')


@admin.register(EmailVerification)
class EmailVerificationAdmin(admin.ModelAdmin):
    list_display = ('user', 'code', 'created_at', 'expires_at')