from django.shortcuts import render, redirect, get_object_or_404
from apps.products.models import ProductModel
from apps.category.models import CategoryModel
from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required

@login_required
@permission_required('products.view_productmodel', raise_exception=True)
def product_list(request):
    products = ProductModel.objects.all()
    context = {
        "products": products
    }
    return render(request, "product_list.html", context)

@permission_required('products.add_productmodel', raise_exception=True)
def product_create(request):
    categories = CategoryModel.objects.all()
    if request.method == "POST":
        product = ProductModel.objects.create(
            title = request.POST.get("title"),
            price = request.POST.get("price"),
            qty = request.POST.get("qty"),
            image = request.FILES.get("image"),
            category_id = request.POST.get("category") or None,
            description = request.POST.get("description")
        )
        product.save()
        return redirect("product_list")

    context = {
        "categories": categories
    }

    return render(request, "product_create.html", context)

@permission_required('products.change_productmodel', raise_exception=True)
def product_update(request, pk):
    categories = CategoryModel.objects.all()
    product = get_object_or_404(ProductModel, id=pk)
    if request.method == "POST":
        product.title = request.POST.get('title')
        product.price = request.POST.get('price')
        product.qty =request.POST.get('qty')
        new_image = request.FILES.get('image')
        if new_image:
            if product.image:
                product.image.delete(save=False)
            product.image = new_image
        product.description =request.POST.get('description')
        product.category_id = request.POST.get('category') or None
        product.save()
        return redirect("product_list")
    
    context ={
        "product":product,
        "categories":categories
    }    
    return render(request, "product_update.html",context)

@permission_required('products.delete_productmodel', raise_exception=True)
def product_delete(request, pk):
    product = get_object_or_404(ProductModel, id=pk)
    if product.image:
        product.image.delete(save=False)
    product.delete()
    return redirect('product_list')
    


