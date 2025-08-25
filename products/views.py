from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Product, Category
from .forms import ProductForm

def product_list(request):
    products = Product.objects.filter(available=True)
    categories = Category.objects.all()
    
    category_id = request.GET.get('category')
    if category_id:
        products = products.filter(category_id=category_id)
    
    context = {
        'products': products,
        'categories': categories,
    }
    return render(request, 'products/product_list.html', context)

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id, available=True)
    context = {
        'product': product,
    }
    return render(request, 'products/product_detail.html', context)

def is_admin_or_comunicador(user):
    return user.is_authenticated and (user.role == 'admin' or user.role == 'comunicador')

@login_required
@user_passes_test(is_admin_or_comunicador)
def product_manage(request):
    products = Product.objects.all()
    context = {
        'products': products,
    }
    return render(request, 'products/product_manage.html', context)

@login_required
@user_passes_test(is_admin_or_comunicador)
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Producto "{product.name}" creado exitosamente.')
            return redirect('product_manage')
    else:
        form = ProductForm()
    
    context = {
        'form': form,
        'title': 'Crear Nuevo Producto',
    }
    return render(request, 'products/product_form.html', context)

@login_required
@user_passes_test(is_admin_or_comunicador)
def product_edit(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Producto "{product.name}" actualizado exitosamente.')
            return redirect('product_manage')
    else:
        form = ProductForm(instance=product)
    
    context = {
        'form': form,
        'title': f'Editar Producto: {product.name}',
        'product': product,
    }
    return render(request, 'products/product_form.html', context)

@login_required
@user_passes_test(is_admin_or_comunicador)
def product_delete(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        product_name = product.name
        product.delete()
        messages.success(request, f'Producto "{product_name}" eliminado exitosamente.')
        return redirect('product_manage')
    
    context = {
        'product': product,
    }
    return render(request, 'products/product_confirm_delete.html', context)