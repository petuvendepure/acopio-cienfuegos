from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import News
from .forms import NewsForm

def news_list(request):
    news = News.objects.filter(is_published=True)
    context = {
        'news_list': news,
    }
    return render(request, 'news/news_list.html', context)

def news_detail(request, news_id):
    news = get_object_or_404(News, id=news_id)
    context = {
        'news': news,
    }
    return render(request, 'news/news_detail.html', context)

def is_admin_or_comunicador(user):
    return user.is_authenticated and (user.role == 'admin' or user.role == 'comunicador')

@login_required
@user_passes_test(is_admin_or_comunicador)
def news_manage(request):
    news = News.objects.all()
    context = {
        'news_list': news,
    }
    return render(request, 'news/news_manage.html', context)

@login_required
@user_passes_test(is_admin_or_comunicador)
def news_create(request):
    if request.method == 'POST':
        form = NewsForm(request.POST, request.FILES)
        if form.is_valid():
            news = form.save(commit=False)
            news.author = request.user
            news.save()
            messages.success(request, f'Noticia "{news.title}" creada exitosamente.')
            return redirect('news_manage')
    else:
        form = NewsForm()
    
    context = {
        'form': form,
        'title': 'Crear Nueva Noticia',
    }
    return render(request, 'news/news_form.html', context)

@login_required
@user_passes_test(is_admin_or_comunicador)
def news_edit(request, news_id):
    news = get_object_or_404(News, id=news_id)
    
    if request.method == 'POST':
        form = NewsForm(request.POST, request.FILES, instance=news)
        if form.is_valid():
            news = form.save()
            messages.success(request, f'Noticia "{news.title}" actualizada exitosamente.')
            return redirect('news_manage')
    else:
        form = NewsForm(instance=news)
    
    context = {
        'form': form,
        'title': f'Editar Noticia: {news.title}',
        'news': news,
    }
    return render(request, 'news/news_form.html', context)

@login_required
@user_passes_test(is_admin_or_comunicador)
def news_delete(request, news_id):
    news = get_object_or_404(News, id=news_id)
    
    if request.method == 'POST':
        news_title = news.title
        news.delete()
        messages.success(request, f'Noticia "{news_title}" eliminada exitosamente.')
        return redirect('news_manage')
    
    context = {
        'news': news,
    }
    return render(request, 'news/news_confirm_delete.html', context)