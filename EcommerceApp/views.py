from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from . models import Product
from .forms import ProductForm
from . models import Category
from .forms import CategoryForm
from django.core.paginator import Paginator
from .forms import RegisterForm


# login page
def home(request):
    if request.method =='POST':
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            if user.is_superuser:
                return redirect('admin_dashboard')
    return render (request,'home.html')


def admin_dashboard(request):
    return render(request,'admin_dashboard.html')


# categery

def add_category(request):
    if request.method == "POST" :
        form = CategoryForm(request.POST or None)
        if form.is_valid():
            form.save()
            messages.success(request,"Category added.")
            return redirect('categorylist')
    else:
        form=CategoryForm()
    return render(request,'add_catogery.html', {'form': form,'title':'Add Category'})

def categorylist(request):
    search_query = request.GET.get("search", "")
    if search_query:
        categories = Category.objects.filter(name__icontains=search_query)
    else:
        categories = Category.objects.all().order_by("-id")
    paginator = Paginator(categories, 6)   # show 10 messages per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
 
    return render(request, 'categorylist.html', {'page_obj':  page_obj})

def edit_category(request,id):
    category = get_object_or_404(Category, id=id)
    form = CategoryForm(request.POST or None, instance=category)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Category updated.")
        return redirect('categorylist')
    return render(request, 'add_catogery.html', {'form': form,'title':'Edit Category'})

def delete_category(request, id):
    category = get_object_or_404(Category, id=id)
    if request.method == "POST":
        category.delete()
        messages.success(request, "Category deleted.")
        return redirect('categorylist')
    return render(request, 'deletecate.html', {'object': category})


def product_list(request):
    search=request.GET.get("search")
    cate =request.GET.get("category")
    categorylist=Category.objects.all()
    if search:
        product=Product.objects.filter(name__icontains=search)
    elif cate :
        product=Product.objects.filter(category__id=cate)
    else:
        product= Product.objects.all().order_by("-id")
    paginator = Paginator(product, 6)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'product.html', {'page_obj':  page_obj,'categories':categorylist})

def add_product(request):
    if request.method == "POST" :
        form = ProductForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request,"product added.")
            return redirect('product_list')
    else:
        form=ProductForm()
    return render(request,'addproduct.html', {'forms': form,'title':'Add product'})


def edit_product(request, pk):
    product = get_object_or_404(Product, id=pk)
    form = ProductForm(request.POST or None, request.FILES or None, instance=product)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Product updated.")
        return redirect('product_list')
    return render(request, 'product.html', {'forms': form})

def delete_product(request, pk):
    product = get_object_or_404(Product, id=pk)
    if request.method == "POST":
        product.delete()
        messages.success(request, "Product deleted.")
        return redirect('product_list')
    return render(request, 'deleteprod.html', {'object': product})

def product_filter(request, category_id):
    category = Category.objects.get(id=category_id)
    products = Product.objects.filter(category=category)

    return render(request, "product.html", {
        "category": category,
        "products": products
    })

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            User.objects.create_user(username=username, email=email, password=password)
            messages.success(request, "Registration successful! Please login.")
            return redirect('login')
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})

