from django.shortcuts import redirect, render, get_object_or_404
from apps.products.models import ProductModel
from apps.category.models import CategoryModel
from django.db.models import Q
from django.core.paginator import Paginator
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from apps.cart.models import CartModel
from django.contrib.auth.decorators import login_required

from django.conf import settings
import string
import secrets



def index(request):
    products = ProductModel.objects.all()[:4]

    context = {
        "products": products
    }

    return render(request, "index.html", context)

@login_required
def shop(request):
    category = CategoryModel.objects.all()
    shop = ProductModel.objects.all()


    
    category_id = request.GET.get("category","")

    search = request.GET.get("search","").strip()

    if search:
        shop = shop.filter(Q(title__icontains=search)|Q(description__icontains=search)|Q(category__name__icontains=search))

    if category_id:
        shop = shop.filter(category_id=category_id)

    paginator = Paginator(shop,4)
    page_number = request.GET.get("page")
    shop = paginator.get_page(page_number)
        

    context = {
        "shop": shop,
        "category":category,
        "selected_category":category_id,
        "search":search
    }
    return render(request, "shop.html", context)

def user_register(request):
    if request.method == "POST":
        username = request.POST.get("name")
        email = request.POST.get("useremail")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
          messages.error(request, "Passwords do not match.")
          return redirect('register')

        if User.objects.filter(username=username).exists():
          messages.error(request, "Username already exists.")
          return redirect('register')
        else:
                
            User.objects.create_user(
                username=username,
                email=email,
                password=password,
            )
            messages.info(request, "Register successfully.")
            return redirect('login')

           
           
        
    return render(request, "register.html")



def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "Logged in successfully.")
            return redirect('index')
        else:
            messages.error(request, "Invalid username or password.")
            return redirect('login')
    return render(request, "login.html")

def user_logout(request):
    logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect('index')

@login_required
def cart_list(request):
    cart, created = CartModel.objects.get_or_create(user=request.user)

    products = cart.products.all()

    total_price = sum(product.price for product in products)

    context = {
        "products": products,
        "total_price": total_price,
    }   
    return render(request, "cart.html", context)

@login_required
def add_to_cart(request, pk):
    product =get_object_or_404(ProductModel, id=pk)

    cart, created = CartModel.objects.get_or_create(user=request.user)

    cart.products.add(product)
   

    return redirect('cart')

@login_required
def remove_from_cart(request, pk):
    product = get_object_or_404(ProductModel, id=pk)
    cart = get_object_or_404(CartModel, user=request.user)
    cart.products.remove(product)
    messages.success(request, "Product removed from your cart.")
    return redirect('cart')

def page_not_found(request):
    return render(request,"page_not_found.html")


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')





  