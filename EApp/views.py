from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib import messages
from .models import *
from .forms import *
from django.db.models import Q

def DashboardPage(request):
    if request.user.is_authenticated and request.user.user == 'admin':
        try:
            admin = AdminModel.objects.get(user=request.user)
            products = ProductModel.objects.filter(user=admin)
        except AdminModel.DoesNotExist:
            messages.error(request, 'Update admin profile')
            return redirect('adminp')
    else:
        products = ProductModel.objects.all()

    if request.method == 'GET':
        search = request.GET.get('search','')
        products = ProductModel.objects.filter(
            Q(name__icontains = search)|
            Q(category__name__icontains = search)
        )
        
    cont={
        'products':products,
        'title':'Available Products',
        
    }
    return render(request, 'pages/dashboard.html', cont)


def RegisterPage(request):
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Register Successful')
        return redirect('login')

    cont={
        'form':form,
        'title':'Registration Form',
        'btn':'Register'
    }
    return render(request, 'pages/BaseForm.html', cont)





def LoginPage(request):
    form = LoginForm(request, request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        login(request, user)
        messages.success(request, 'Login Successful')
        if request.user.user == 'admin':
            return redirect('adminp')
        else:
            return redirect('customer')


    cont={
        'form':form,
        'title':'Login Form',
        'btn':'Login'
    }
    return render(request, 'pages/BaseForm.html', cont)


def LogoutPage(request):
    logout(request)
    messages.warning(request, 'You are logged out')
    return redirect('dashboard')





def PasscahngePage(request):
    form = PassChangeForm(request.user, request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        update_session_auth_hash(request, user)
        messages.success(request, 'Password changed Successfully')
        return redirect('dashboard')

    cont={
        'form':form,
        'title':'Password change Form',
        'btn':'Change'
    }
    return render(request, 'pages/BaseForm.html', cont)




def AdminPage(request):
    try:
        admin = AdminModel.objects.get(user=request.user)
    except AdminModel.DoesNotExist:
        admin = AdminModel.objects.create(user=request.user)
    form = AdminForm(request.POST or None, instance = admin)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Profile Updated Successfully')
        return redirect('dashboard')

    cont={
        'form':form,
        'title':'Profile Update Form',
        'btn':'Update'
    }
    return render(request, 'pages/BaseForm.html', cont)



def CustomerPage(request):
    try:
        customer = CustomerModel.objects.get(user=request.user)
    except CustomerModel.DoesNotExist:
        customer = CustomerModel.objects.create(user=request.user)
    form = CustomerForm(request.POST or None, instance = customer)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Profile Updated Successfully')
        return redirect('dashboard')

    cont={
        'form':form,
        'title':'Profile Update Form',
        'btn':'Update'
    }
    return render(request, 'pages/BaseForm.html', cont)




def CategoryPage(request):
    form = CategoryForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Category added Successfully')
        return redirect('category')

    cate = CategoryModel.objects.all()

    cont={
        'form':form,
        'title':'Category add Form',
        'btn':'Add',
        'cate':cate,
    }
    return render(request, 'pages/BaseForm.html', cont)



def CategoryDeletePage(request, id):
    CategoryModel.objects.get(id=id).delete()
    messages.warning(request, 'Category Deleted')
    return redirect('category')




def ProductPage(request, id=None):
    try:

        product = ProductModel.objects.get(id=id)
    except ProductModel.DoesNotExist:
        
        product = None
    form = ProductForm(request.POST or None, request.FILES or None, instance = product)
    if request.method == 'POST' and form.is_valid():
        user = form.save(commit=False)
        user.user = AdminModel.objects.get(user=request.user)
        user.save()
        messages.success(request, 'Product added Successfully')
        return redirect('dashboard')


    cont={
        'form':form,
        'title':'Product add Form',
        'btn':'Add',
    
    }
    return render(request, 'pages/BaseForm.html', cont)



def ProductDeletePage(request, id):
    ProductModel.objects.get(id=id).delete()
    messages.warning(request, 'Product Deleted')
    return redirect('dashboard')



def ViewPage(request, id):
    try:
        product = ProductModel.objects.get(id=id)
    except ProductModel.DoesNotExist:        
        messages.error(request, 'Invalid Product')
    
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity'))
        total = product.price*quantity

        OrderModel.objects.create(
            total = total,
            quantity= quantity,
            status = 'Pending',
            product = product,
            user = CustomerModel.objects.get(user=request.user)
        )
        messages.success(request, 'Product Ordered Successfully')
        return redirect('orderlist')


    cont={
        'product' : product,
        'title':'Product View Page',    
    }
    return render(request, 'pages/view.html', cont)



def OrderlistPage(request):
    
    if request.user.user == 'customer':        
        try:
            user = CustomerModel.objects.get(user=request.user)
            products = OrderModel.objects.filter(user=user)
        except OrderModel.DoesNotExist:
            messages.error(request, 'You have no order')
    elif request.user.user == 'admin': 
        try:
            user = AdminModel.objects.get(user=request.user)
            products = OrderModel.objects.filter(product__user=user)
        except OrderModel.DoesNotExist:
            messages.error(request, 'You have no order')

    if request.method == 'GET':
        search = request.GET.get('search','')
        products = OrderModel.objects.filter(
            Q(product__name__icontains = search)|
            Q(product__category__name__icontains = search)
        )
         
    cont={
        'products': products,
        'title':'Order List'
    }

    return render(request, 'pages/orderlist.html', cont)


def StatusChangePage(request, id, s_name):
    product=OrderModel.objects.get(id=id)
    product.status = s_name
    product.save()
    messages.success(request, 'Status changed Succesfully')
    return redirect('orderlist')



def OrderDeletePage(request, id):
    OrderModel.objects.get(id=id).delete()
    messages.warning(request, 'Order Deleted')
    return redirect('orderlist')






# Create your views here.
