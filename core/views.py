from django.shortcuts import render
from branches.models import Branch
from products.models import Product
from news.models import News

def home(request):
    branches = Branch.objects.all()[:5]  # Mostrar 5 sucursales en la página principal
    main_products = Product.objects.filter(is_main=True)[:6]  # 6 productos principales
    latest_news = News.objects.filter(is_published=True)[:3]  # 3 noticias más recientes
    
    context = {
        'branches': branches,
        'main_products': main_products,
        'latest_news': latest_news,
    }
    return render(request, 'core/home.html', context)

def about(request):
    return render(request, 'core/about.html')

def services(request):
    return render(request, 'core/services.html')

def contact(request):
    return render(request, 'core/contact.html')