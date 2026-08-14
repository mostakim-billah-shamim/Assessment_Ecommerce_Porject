from django.urls import path
from .views import *

urlpatterns = [
    path('', DashboardPage, name='dashboard'),
    
    path('register/', RegisterPage, name='register'),
    path('login/', LoginPage, name='login'),
    path('logout/', LogoutPage, name='logout'),
    path('passcahnge/', PasscahngePage, name='passcahnge'),


    path('adminp/', AdminPage, name='adminp'),

    path('product/', ProductPage, name='product'),
    path('product_edit/<int:id>/', ProductPage, name='product_edit'),
    path('product_del/<int:id>/', ProductDeletePage, name='product_del'),

    path('view/<int:id>/', ViewPage, name='view'),
    path('category/', CategoryPage, name='category'),
    path('cate_del/<int:id>/', CategoryDeletePage, name='cate_del'),


    path('customer/', CustomerPage, name='customer'),
    path('order_del/<int:id>/', OrderDeletePage, name='order_del'),
    path('status/<int:id>/<str:s_name>/', StatusChangePage, name='status'),

    path('orderlist/', OrderlistPage, name='orderlist'),
]