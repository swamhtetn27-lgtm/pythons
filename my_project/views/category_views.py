from django.apps import apps
from django.shortcuts import render, redirect, get_object_or_404
from apps.category.models import CategoryModel
from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required

@login_required
@permission_required('category.view_categorymodel', raise_exception=True)
def category_list(request):
    categories = CategoryModel.objects.all().order_by('created_at')
    context = {
        'categories': categories,
    }
    return render(request, "category_list.html",context) 


@permission_required('category.add_categorymodel', raise_exception=True)
def category_create(request):
    if request.method == 'POST':
        category = CategoryModel.objects.create(
            name=request.POST.get('name'),
        )
        category.save()
        messages.success(request, "Category create successfully")
        return redirect('category_list')

   

    
    return render(request, "category_create.html")  

@permission_required('category.change_categorymodel', raise_exception=True)
def category_update(request, pk):
    category = get_object_or_404(CategoryModel, id=pk)
    if request.method == 'POST':
        category.name = request.POST.get('name')
        category.save()
        messages.warning(request, "Category update successfully")
        return redirect('category_list')

    context = {
            'category': category
    }

    return render(request, "category_update.html", context)
@permission_required('category.delete_categorymodel', raise_exception=True)
def category_delete(request, pk):
    category = get_object_or_404(CategoryModel, id=pk)
    category.delete()
    messages.error(request, "Category delete successfully")
    return redirect('category_list') 
 
