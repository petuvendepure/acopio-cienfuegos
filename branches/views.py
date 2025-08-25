from django.shortcuts import render, get_object_or_404
from .models import Branch

def branch_list(request):
    branches = Branch.objects.all()
    mipymes = Branch.objects.filter(is_mipyme=True)
    
    # ELIMINAR las asignaciones de atributos dinámicos
    # Los métodos ya están disponibles en cada instancia de Branch
    
    context = {
        'branches': branches,
        'mipymes': mipymes,
    }
    return render(request, 'branches/branch_list.html', context)

def branch_detail(request, branch_id):
    branch = get_object_or_404(Branch, id=branch_id)
    products = branch.get_products()
    main_product = branch.get_main_product()
    
    context = {
        'branch': branch,
        'products': products,
        'main_product': main_product,
    }
    return render(request, 'branches/branch_detail.html', context)