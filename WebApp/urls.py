from django.urls import path
from WebApp import views

urlpatterns=[
    path('home/',views.home,name='home'),
    path('about/', views.about, name='about'),
    path('products/', views.products, name='products'),
    path('Categories/<cat_name>', views.filtered_products, name='filtered_products'),
    path('single_product/<int:p_id>/', views.single_product, name='single_product'),
    path('contact/', views.contact, name='contact'),
    path('save_contact/', views.save_contact, name='save_contact'),
    path('signin/', views.signin, name='signin'),
    path('signup/', views.signup, name='signup'),
    path('save_signup/', views.save_signup, name='save_signup'),
    path('user_login/', views.user_login, name='user_login'),
    path('user_logout/', views.user_logout, name='user_logout'),
    path('cart/', views.cart, name='cart'),
    path('save_cart/', views.save_cart, name='save_cart'),
    path('delete_cart_items/<int:c_id>/', views.delete_cart_items, name='delete_cart_items'),

]