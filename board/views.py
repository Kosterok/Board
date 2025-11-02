from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import login
from django.utils import timezone
from django.db.models import Count

from .models import Ad, Category, Response, EmailVerification
from .forms import AdForm, ResponseForm, SignupForm, VerifyEmailForm
from .emails import send_templated_mail
from django.conf import settings

def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = False
            user.set_password(form.cleaned_data['password1'])
            user.save()
            ver = EmailVerification.create_for_user(user)
            ctx = {"user": user, "code": ver.code, "site": settings.SITE_URL}
            send_templated_mail(
                subject='Подтверждение регистрации',
                to_email=user.email,
                txt_template='emails/verification_email.txt',
                html_template='emails/verification_email.html',
                context=ctx,
            )
            request.session['pending_user_id'] = user.id
            messages.success(request, 'Мы отправили код подтверждения на ваш e‑mail')
            return redirect('board:verify_email')
    else:
        form = SignupForm()
    return render(request, 'registration/signup.html', {'form': form})


def verify_email_view(request):
    pending_user_id = request.session.get('pending_user_id')
    if not pending_user_id:
        messages.error(request, 'Нет пользователя для подтверждения')
        return redirect('signup')

    user_ver = EmailVerification.objects.filter(user_id=pending_user_id).first()
    if not user_ver:
        messages.error(request, 'Код подтверждения не найден. Зарегистрируйтесь заново.')
        return redirect('signup')

    if request.method == 'POST':
        form = VerifyEmailForm(request.POST)
        if form.is_valid():
            if user_ver.is_valid() and form.cleaned_data['code'] == user_ver.code:
                user = user_ver.user
                user.is_active = True
                user.save(update_fields=['is_active'])
                user_ver.delete()
                login(request, user)
                messages.success(request, 'E‑mail подтверждён')
                return redirect('board:ad_list')
            else:
                messages.error(request, 'Неверный или просроченный код')
    else:
        form = VerifyEmailForm()
    return render(request, 'registration/verify_email.html', {'form': form})

def ad_list(request):
    ads = Ad.objects.select_related('author', 'category').annotate(num_responses=Count('responses'))
    categories = Category.objects.all()
    return render(request, 'board/ad_list.html', {'ads': ads, 'categories': categories})


def ad_detail(request, pk):
    ad = get_object_or_404(Ad.objects.select_related('author', 'category'), pk=pk)
    responses = ad.responses.select_related('author')
    form = ResponseForm()
    return render(request, 'board/ad_detail.html', {'ad': ad, 'responses': responses, 'form': form})


@login_required
def ad_create(request):
    if request.method == 'POST':
        form = AdForm(request.POST)
        if form.is_valid():
            ad = form.save(commit=False)
            ad.author = request.user
            ad.save()
            messages.success(request, 'Объявление создано')
            return redirect('board:ad_detail', pk=ad.pk)
    else:
        form = AdForm()
    return render(request, 'board/ad_form.html', {'form': form})


@login_required
def response_create(request, pk):
    ad = get_object_or_404(Ad, pk=pk)
    if request.method == 'POST':
        form = ResponseForm(request.POST)
        if form.is_valid():
            resp = form.save(commit=False)
            resp.ad = ad
            resp.author = request.user
            resp.save()
            messages.success(request, 'Отклик отправлен автору объявления')
            return redirect('board:ad_detail', pk=ad.pk)
    else:
        form = ResponseForm()
    return render(request, 'board/response_form.html', {'form': form, 'ad': ad})


@login_required
def responses_moderation(request):
    ads = Ad.objects.filter(author=request.user)
    responses = Response.objects.filter(ad__in=ads, is_accepted=False).select_related('ad', 'author')
    return render(request, 'board/responses_moderation.html', {'responses': responses})


@login_required
def accept_response(request, response_id):
    resp = get_object_or_404(Response, id=response_id, ad__author=request.user)
    resp.is_accepted = True
    resp.save(update_fields=['is_accepted'])
    # письмо автору отклика
    ctx = {"response": resp, "ad": resp.ad, "site": settings.SITE_URL}
    if resp.author.email:
        send_templated_mail(
            subject=f"Ваш отклик принят: {resp.ad.title}",
            to_email=resp.author.email,
            txt_template='emails/response_accepted.txt',
            context=ctx,
        )
    messages.success(request, 'Отклик принят, письмо отправлено')
    return redirect('board:responses_moderation')


@login_required
def toggle_category_subscription(request, slug):
    category = get_object_or_404(Category, slug=slug)
    if request.user in category.subscribers.all():
        category.subscribers.remove(request.user)
        messages.info(request, f'Подписка на «{category.name}» отключена')
    else:
        category.subscribers.add(request.user)
        messages.success(request, f'Оформлена подписка на «{category.name}»')
    return redirect('board:ad_list')